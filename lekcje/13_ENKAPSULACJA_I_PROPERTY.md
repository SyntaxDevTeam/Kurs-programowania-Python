# Python w praktyce — Poziom II — Lekcja 3 (13)

**Poziom:** średniozaawansowany — poziom II  
**Temat:** enkapsulacja, właściwości `@property` i odpowiedzialność klas  
**Czas:** około 60–90 minut (teoria i podstawowe ćwiczenia); projekt i wszystkie zadania możesz rozłożyć na drugie spotkanie  
**Potrzebujesz:** Pythona 3 oraz edytora, np. Thonny lub Visual Studio Code.

> **Jak pracować z lekcją?** Przepisz przykłady do plików `.py`, uruchom je, a następnie zmień jedną wartość i przewidź rezultat. Blok `python-run` zawiera kod do uruchomienia lub gotowe rozwiązanie. W treści **zadań**, kodzie do **uzupełnienia lub naprawienia** i pytaniach **„Co wyświetli program?”** używamy zwykłego `python` — najpierw samodzielnie pomyśl, dopiero potem sprawdź. Fragmenty projektu opisane nazwą pliku uruchamiaj w całości z ZIP, ponieważ współpracują ze sobą. Rozwiązania znajdują się dopiero na końcu.

## Czego nauczysz się w tej lekcji?

Po zakończeniu lekcji będziesz umieć:

- wyjaśnić, dlaczego obiekt powinien pilnować poprawności własnych danych;
- rozróżniać atrybut publiczny, umownie wewnętrzny (`_nazwa`) oraz nazwę z dwoma podkreśleniami (`__nazwa`);
- wykorzystywać `@property` do kontrolowanego odczytu danych;
- stosować `@nazwa.setter` do sprawdzania wartości przed zmianą;
- odróżniać **właściwość** od **metody wykonującej czynność**;
- unikać udostępniania oryginalnych list do swobodnej modyfikacji;
- rozdzielać odpowiedzialność klasy `Ksiazka` i klasy `Biblioteka`;
- sprawdzać, że błędna operacja nie zmieniła poprawnego stanu obiektu;
- przygotować projekt wieloplikowy oparty na zasadach z poprzednich lekcji.

---

## 1. Przypomnienie z lekcji 2 (12)

W poprzedniej lekcji poznaliśmy klasy, obiekty, `self` i `__init__`. Wiesz już, że każdy obiekt może mieć własny stan — czyli aktualne wartości atrybutów.

Spójrz na prostą klasę `Konto`. Każdy obiekt otrzymuje własne saldo.

```python-run
class Konto:
    def __init__(self, saldo):
        self.saldo = saldo

ola = Konto(100)
jan = Konto(50)
print(ola.saldo)
print(jan.saldo)
```

**Wynik:**

```text
100
50
```

W tej wersji nic nie przeszkadza jednak, aby po utworzeniu obiektu wpisać `ola.saldo = -10000`. Python wykona takie przypisanie, choć w naszym modelu konto nie powinno mieć ujemnego salda. Problem nie polega na błędzie składni, lecz na złamaniu **reguł działania programu**.

**Pytanie na rozgrzewkę:** jeśli program pozwala podać dowolne saldo w `__init__`, czy nowy obiekt może być niepoprawny już w chwili utworzenia? Tak — i właśnie od tego zaczniemy.

## 2. Problem: można zepsuć stan obiektu

Najpierw zobaczmy przykład, który działa technicznie, ale prowadzi do nieprawidłowego wyniku.

```python-run
class Konto:
    def __init__(self, saldo):
        self.saldo = saldo

konto = Konto(100)
konto.saldo = -999
print(konto.saldo)
```

**Wynik:**

```text
-999
```

Zapis `konto.saldo = -999` nie wywołuje błędu, bo atrybut jest swobodnie modyfikowany przez kod spoza klasy. Klasa nie pilnuje swoich zasad.

Chcemy doprowadzić do sytuacji, w której nieprawidłowa operacja:

1. zostaje rozpoznana;
2. zostaje odrzucona przez zgłoszenie odpowiedniego wyjątku;
3. **nie zmienia wcześniej poprawnych danych obiektu**.

Tego rodzaju regułę, która ma być zawsze spełniona, nazywamy **niezmiennikiem**. Przykład niezmiennika: „saldo skarbonki nie jest ujemne” albo „liczba wypożyczonych egzemplarzy nie przekracza liczby wszystkich egzemplarzy”.

## 3. Czym jest enkapsulacja?

**Enkapsulacja** to sposób projektowania, w którym obiekt przechowuje swoje dane i udostępnia bezpieczne operacje do pracy z nimi. Kod korzystający z obiektu nie powinien być zmuszony do samodzielnego pilnowania wszystkich reguł.

Porównaj dwa podejścia:

| Bez kontroli | Z kontrolą |
|---|---|
| `konto.saldo -= 50` | `konto.wyplac(50)` |
| Każdy fragment programu sam sprawdza saldo. | Obiekt sprawdza reguły przed wypłatą. |
| Łatwo zapomnieć o walidacji. | Reguła jest w jednym miejscu. |

**Enkapsulacja nie oznacza magicznego ukrycia danych.** W Pythonie ważną rolę odgrywają konwencje nazw oraz przemyślany interfejs klasy. Nie trzeba znać tych wszystkich terminów na pamięć; ważne, aby wiedzieć, *dlaczego* obiekt kontroluje swoje operacje.

## 4. Po co podkreślenie w nazwie `_saldo`?

W Pythonie nazwy wyglądają często podobnie, ale sygnalizują różny sposób użycia:

| Nazwa | Znaczenie |
|---|---|
| `saldo` | Zwykły, publiczny atrybut. |
| `_saldo` | Umownie wewnętrzny atrybut; nie należy zmieniać go poza klasą. |
| `__saldo` | Nazwa, którą Python wewnętrznie przekształca (tzw. *name mangling*). |

Jedno podkreślenie **nie blokuje dostępu**. Kod `konto._saldo = -1` nadal może zadziałać. Jest to sygnał dla programisty: „nie zmieniaj tej wartości bezpośrednio, korzystaj z przewidzianych metod”.

Dwa podkreślenia również nie tworzą niezłamywalnego zabezpieczenia. Ich głównym zadaniem jest unikanie przypadkowych kolizji nazw, zwłaszcza przy dziedziczeniu. Na tym etapie **wystarczy zwykle jedno podkreślenie**.

> **Zapamiętaj:** enkapsulacja w Pythonie opiera się przede wszystkim na dobrze zaprojektowanych metodach i właściwościach, a nie na tajności nazwy atrybutu.

## 5. Walidacja w `__init__` — poprawny stan od początku

Najprostszy krok to sprawdzenie parametrów podczas tworzenia obiektu. Jeśli są błędne, lepiej nie utworzyć poprawnie zainicjalizowanego obiektu, niż zapisać w nim bezsensowne dane.

```python-run
class Prostokat:
    def __init__(self, szerokosc, wysokosc):
        if szerokosc <= 0 or wysokosc <= 0:
            raise ValueError("Boki muszą być dodatnie.")
        self._szerokosc = szerokosc
        self._wysokosc = wysokosc

    def pole(self):
        return self._szerokosc * self._wysokosc

p = Prostokat(3, 4)
print(p.pole())
```

**Wynik:**

```text
12
```

Rozbierzmy ważny fragment na części:

1. `Prostokat(3, 4)` wywołuje metodę `__init__`.
2. `if szerokosc <= 0 or wysokosc <= 0:` sprawdza, czy któryś bok jest nieprawidłowy.
3. Jeśli warunek jest prawdziwy, `raise ValueError(...)` zgłasza błąd.
4. Dalsze przypisania w tej metodzie nie są wykonywane.
5. Dla poprawnych danych atrybuty `_szerokosc` i `_wysokosc` zostają zapisane.

Przykład zakłada, że przekazujemy zwykłe liczby. W dalszych ćwiczeniach dodamy także kontrolę typu danych.

**Ważne:** jeśli klasa potrafi później zmieniać szerokość lub wysokość, sama walidacja w `__init__` nie wystarczy. Musimy kontrolować *każdą dozwoloną drogę zmiany* wartości.

## 6. `@property` — odczyt jak atrybut, logika jak metoda

Znamy już zwykłe metody wywoływane przez nawiasy, np. `obiekt.pole()`. Czasem chcemy, aby wynik był dostępny jak cecha obiektu: `obiekt.pole`.

Do tego służy dekorator **`@property`**. To znacznik umieszczany nad metodą. Python traktuje wtedy wynik tej metody jak wartość właściwości.

```python-run
class Uczen:
    def __init__(self, imie):
        self._imie = imie
        self._oceny = []

    @property
    def imie(self):
        return self._imie

    @property
    def srednia(self):
        if not self._oceny:
            return None
        return sum(self._oceny) / len(self._oceny)

    def dodaj_ocene(self, ocena):
        if type(ocena) is not int or not 1 <= ocena <= 6:
            raise ValueError("Ocena musi być liczbą całkowitą 1–6.")
        self._oceny.append(ocena)

ola = Uczen("Ola")
print(ola.srednia)
ola.dodaj_ocene(4)
ola.dodaj_ocene(6)
print(ola.srednia)
```

**Wynik:**

```text
None
5.0
```

Zwróć uwagę na różnicę:

- `ola.dodaj_ocene(4)` — **metoda** wykonująca czynność; ma nawiasy;
- `ola.srednia` — **właściwość** obliczana podczas odczytu; nie zapisujemy nawiasów;
- `ola.imie` — właściwość tylko do odczytu, udostępniająca `_imie`.

Wartość `srednia` zmienia się, gdy dopiszemy ocenę, mimo że nie zapisujemy oddzielnego atrybutu `_srednia`. Właściwość oblicza ją z aktualnych danych.

**Nie pomyl:** `@property` nie jest zwykłym komentarzem. To specjalna składnia Pythona, która zmienia sposób dostępu do metody.

Jeśli właściwość ma tylko metodę odczytu, przypisanie `ola.imie = "Jan"` zwykle wywoła `AttributeError`. **Nie oznacza to jednak, że `_imie` jest technicznie niemożliwe do zmiany** — to nadal konwencja.

## 7. `@nazwa.setter` — sprawdzanie danych przy zmianie

Czasem właściwość ma nie tylko wyświetlać wartość, ale pozwalać także ją zmieniać. Warunkiem jest przejście przez kontrolę poprawności.

Dla ceny produktu chcemy, aby możliwe było `produkt.cena_grosze = 500`, ale nie `produkt.cena_grosze = -50`.

```python-run
class Produkt:
    def __init__(self, nazwa, cena_grosze):
        self.nazwa = nazwa
        self._cena_grosze = 0
        self.cena_grosze = cena_grosze

    @property
    def cena_grosze(self):
        return self._cena_grosze

    @cena_grosze.setter
    def cena_grosze(self, nowa_cena):
        if type(nowa_cena) is not int or nowa_cena < 0:
            raise ValueError("Cena nie może być ujemna i musi być liczbą groszy.")
        self._cena_grosze = nowa_cena

p = Produkt("Zeszyt", 450)
p.cena_grosze = 500
print(p.cena_grosze)
```

**Wynik:**

```text
500
```

Prześledźmy wywołanie `p.cena_grosze = 500`:

| Etap | Co robi Python? |
|---|---|
| 1 | Widzi przypisanie do właściwości `cena_grosze`. |
| 2 | Wywołuje setter oznaczony `@cena_grosze.setter`. |
| 3 | Przekazuje nową wartość jako `nowa_cena`. |
| 4 | Sprawdza, czy wartość jest poprawna. |
| 5 | Dopiero potem zapisuje ją w `self._cena_grosze`. |

W getterze zapisujemy `return self._cena_grosze`, a w setterze `self._cena_grosze = nowa_cena`. **Nie przypisuj wewnątrz settera do `self.cena_grosze`**, bo setter wywołałby sam siebie ponownie i ponownie, aż do błędu `RecursionError`.

Dlaczego używamy `type(nowa_cena) is not int`? W Pythonie wartość `True` jest traktowana jako podtyp `int` przy `isinstance(True, int)`. Dla liczby groszy zwykle nie chcemy przyjmować wartości logicznej, więc sprawdzamy dokładny typ.

## 8. Kiedy używać settera, a kiedy metody?

To jedna z najważniejszych decyzji w tej lekcji.

- **Właściwość** nadaje się do odczytu cechy (`ksiazka.tytul`, `ksiazka.dostepne`) oraz prostego ustawienia pojedynczej wartości z walidacją (`produkt.cena_grosze = 500`).
- **Metoda** jest lepsza, gdy wykonujemy działanie zmieniające stan w określony sposób (`ksiazka.wypozycz()`, `skarbonka.wyplac(300)`).

Niektórych zmian nie powinno się udostępniać jako zwykłego przypisania. Przykładowo, wykonanie wypłaty musi sprawdzić nie tylko poprawność kwoty, ale również dostępne środki. W takiej sytuacji nazwa `wyplac()` mówi dużo więcej niż bezpośrednie ustawienie `saldo`.

Spróbuj odpowiedzieć: co lepiej opisuje działanie „oznacz bilet jako anulowany” — `bilet.aktywny = False` czy `bilet.anuluj()`? W większości takich przypadków metoda `anuluj()` wyraźniej pokazuje intencję i umożliwia sprawdzenie reguł.

## 9. Kontrolowana operacja zmieniająca stan

Przeanalizujemy skarbonkę. W tej klasie saldo można **odczytać**, ale nie przewidziano bezpośredniego ustawiania. Zmieniają je tylko metody `wplac()` i `wyplac()`.

```python-run
class Skarbonka:
    def __init__(self):
        self._saldo = 0

    @property
    def saldo(self):
        return self._saldo

    def wplac(self, grosze):
        if type(grosze) is not int or grosze <= 0:
            raise ValueError("Wpłata musi być dodatnią liczbą groszy.")
        self._saldo += grosze

    def wyplac(self, grosze):
        if type(grosze) is not int or grosze <= 0:
            raise ValueError("Wypłata musi być dodatnią liczbą groszy.")
        if grosze > self._saldo:
            raise ValueError("Za mało środków.")
        self._saldo -= grosze

s = Skarbonka()
s.wplac(1000)
s.wyplac(250)
print(s.saldo)
```

**Wynik:**

```text
750
```

**Najważniejsze: najpierw sprawdź, dopiero potem zmieniaj.** W metodzie `wyplac()` wykonujemy dwa kontrole: czy kwota jest dodatnią liczbą groszy oraz czy mamy tyle środków. Dopiero po przejściu obu warunków wykonujemy `self._saldo -= grosze`.

Gdybyśmy najpierw zmniejszyli saldo, a dopiero potem sprawdzili wynik, niepoprawna operacja mogłaby zostawić błędny stan. To bardzo ważny nawyk, nie tylko przy pieniądzach, lecz także w rezerwacjach, magazynach czy punktacji.

## 10. Ukryta lista wcale nie musi być bezpieczna

Załóżmy, że klasa przechowuje listę zadań. Nie chcemy, aby ktoś modyfikował ją z pominięciem metody `dodaj()`.

**Ryzykowny pomysł:** getter zwraca oryginalną listę. Wtedy kod z zewnątrz może użyć `.append()` i obejść wszystkie reguły klasy.

**Praktyczne rozwiązanie:** zwrócić **krotkę** z zawartością listy.

```python-run
class Plan:
    def __init__(self):
        self._zadania = []

    def dodaj(self, nazwa):
        self._zadania.append(nazwa)

    @property
    def zadania(self):
        return tuple(self._zadania)

p = Plan()
p.dodaj("Nauka")
widok = p.zadania
print(widok)
# widok.append("Inne") byłoby błędem: krotka nie ma append().
```

**Wynik:**

```text
('Nauka',)
```

Krotka (`tuple`) nie posiada metody `append()`. Wywołujący może zobaczyć elementy, ale nie dopisze nowego elementu do wewnętrznej listy przez zwróconą krotkę.

To rozwiązanie chroni **strukturę listy**. Jeżeli jej elementy byłyby obiektami, które same można zmieniać, zwrócona krotka nie uczyni ich automatycznie niezmiennymi. To ważne ograniczenie, które warto znać.

## 11. Odpowiedzialność klasy — co powinno do niej należeć?

Zasada jest prosta: **jedna klasa powinna mieć wyraźnie określony cel**.

W szkolnej bibliotece:

- `Ksiazka` pilnuje swojego tytułu, liczby egzemplarzy, wypożyczeń i zwrotów;
- `Biblioteka` pilnuje katalogu i tego, jak znaleźć odpowiednią książkę;
- `main.py` odpowiada za wyświetlanie menu i pobieranie danych od użytkownika.

Dzięki temu nie musimy mieszać komunikatów `print()`, odczytu `input()` i logiki wypożyczeń w jednej metodzie.

W tej lekcji nie wprowadzamy jeszcze skomplikowanych wzorców projektowych. Wystarczy nauczyć się zadawać pytanie: **„Czy ta czynność naprawdę należy do tego obiektu?”**

### Czego unikać?

Klasa `Ksiazka` nie powinna sama wyszukiwać wszystkich innych książek. Klasa `Biblioteka` nie powinna ręcznie zmieniać `ksiazka._wypozyczone` — powinna wywołać `ksiazka.wypozycz()`.

Zobacz jeszcze niewielki przykład kontrolowanej właściwości temperatury.

```python-run
class Termometr:
    def __init__(self, temperatura):
        self._temperatura = 0
        self.temperatura = temperatura

    @property
    def temperatura(self):
        return self._temperatura

    @temperatura.setter
    def temperatura(self, nowa):
        if nowa < -273.15:
            raise ValueError("Temperatura nie może być poniżej zera bezwzględnego.")
        self._temperatura = nowa

termometr = Termometr(20)
termometr.temperatura = 23
print(termometr.temperatura)
```

**Wynik:**

```text
23
```

Ten przykład ułatwia zauważenie, że walidację można powiązać z właściwością. Zakłada jednak poprawny numeryczny typ wejścia; w ćwiczeniach dopiszemy pełną kontrolę podstawowych typów.

## 12. Projekt główny — biblioteka szkolna z kontrolą stanu

W poprzedniej lekcji zbudowaliśmy prostą bibliotekę, aby nauczyć się tworzyć klasy. Teraz rozwiniemy ten pomysł, dodając **niezmienniki**, właściwości i metody kontrolujące działanie programu.

Wymagania projektu:

1. Każda książka ma niepusty kod i tytuł.
2. Liczba egzemplarzy musi być dodatnią liczbą całkowitą.
3. Nie wolno wypożyczyć więcej egzemplarzy, niż jest dostępnych.
4. Nie można zwrócić książki, jeżeli nie ma żadnego wypożyczonego egzemplarza.
5. Nie wolno dodać do katalogu dwóch książek o tym samym kodzie.
6. Tytuł może się zmieniać, ale nie może być pusty.
7. Przypadek błędny powoduje `ValueError` i **nie zostawia uszkodzonego stanu**.

**Struktura katalogu:**

```text
projekt_biblioteka/
├── ksiazka.py       # stan i zachowanie książki
├── biblioteka.py    # katalog wielu książek
├── main.py          # menu programu
└── testy.py         # sprawdzenie reguł
```

Nie dodajemy w tej lekcji zapisu do plików: celowo skupiamy się na obiektach. Dane znikają po zamknięciu programu, ponieważ przechowujemy je w pamięci. Zapisywanie plików poznaliśmy już na poziomie I.

## 13. Projekt — plik `ksiazka.py`

To serce naszych reguł. Zwróć uwagę na właściwości tylko do odczytu (`kod`, `dostepne`) oraz setter tytułu. Wypożyczenie i zwrot są metodami, a nie ustawianiem licznika przez inny moduł.

```python-run
class Ksiazka:
    def __init__(self, kod, tytul, egzemplarze):
        if not isinstance(kod, str) or not kod.strip():
            raise ValueError("Kod nie może być pusty.")
        if not isinstance(tytul, str) or not tytul.strip():
            raise ValueError("Tytuł nie może być pusty.")
        if type(egzemplarze) is not int or egzemplarze < 1:
            raise ValueError("Liczba egzemplarzy musi być dodatnią liczbą całkowitą.")

        self._kod = kod.strip()
        self._tytul = tytul.strip()
        self._egzemplarze = egzemplarze
        self._wypozyczone = 0

    @property
    def kod(self):
        return self._kod

    @property
    def tytul(self):
        return self._tytul

    @tytul.setter
    def tytul(self, nowy_tytul):
        if not isinstance(nowy_tytul, str) or not nowy_tytul.strip():
            raise ValueError("Tytuł nie może być pusty.")
        self._tytul = nowy_tytul.strip()

    @property
    def dostepne(self):
        return self._egzemplarze - self._wypozyczone

    @property
    def wypozyczone(self):
        return self._wypozyczone

    def wypozycz(self):
        if self.dostepne == 0:
            raise ValueError("Brak wolnych egzemplarzy.")
        self._wypozyczone += 1

    def zwroc(self):
        if self._wypozyczone == 0:
            raise ValueError("Nie ma egzemplarzy do zwrotu.")
        self._wypozyczone -= 1

    def __str__(self):
        return f"{self.kod}: {self.tytul} (dostępne: {self.dostepne})"
```

### Analiza najważniejszych fragmentów

- `self._wypozyczone = 0` — na początku wszystkie egzemplarze są dostępne.
- `dostepne` to właściwość obliczana jako różnica między całkowitą liczbą egzemplarzy a liczbą wypożyczonych.
- `wypozycz()` najpierw sprawdza dostępność, dopiero potem zwiększa licznik.
- `zwroc()` sprawdza, czy w ogóle jest co oddać, dopiero potem zmniejsza licznik.
- `tytul` ma getter i setter, natomiast `kod` nie ma settera — użytkownik klasy nie powinien go zwyczajnie zmieniać.

**Sprawdź samodzielnie w kodzie:** gdzie dokładnie jest zapewniona reguła `0 <= wypozyczone <= egzemplarze`? Odpowiedź: w wartości początkowej oraz w warunkach metod zmieniających licznik.

## 14. Projekt — plik `biblioteka.py`

Teraz tworzymy klasę, która przechowuje wiele obiektów `Ksiazka` w słowniku. Nie zajmuje się samodzielnie stanem pojedynczej książki — przekazuje żądanie do odpowiedniego obiektu.

```python-run
from ksiazka import Ksiazka


class Biblioteka:
    def __init__(self):
        self._ksiazki = {}

    def dodaj(self, ksiazka):
        if not isinstance(ksiazka, Ksiazka):
            raise TypeError("Można dodać wyłącznie obiekt Ksiazka.")
        if ksiazka.kod in self._ksiazki:
            raise ValueError("Książka o takim kodzie już istnieje.")
        self._ksiazki[ksiazka.kod] = ksiazka

    def znajdz(self, kod):
        if kod not in self._ksiazki:
            raise ValueError("Nie znaleziono książki o podanym kodzie.")
        return self._ksiazki[kod]

    def wszystkie(self):
        return tuple(self._ksiazki.values())

    def wypozycz(self, kod):
        self.znajdz(kod).wypozycz()

    def zwroc(self, kod):
        self.znajdz(kod).zwroc()
```

### Dlaczego tak?

- `_ksiazki` jest słownikiem, w którym kluczem jest niepowtarzalny kod książki.
- `dodaj()` odrzuca niepoprawny typ obiektu i powtarzający się kod.
- `znajdz()` zgłasza `ValueError`, jeżeli kodu nie ma w katalogu.
- `wszystkie()` udostępnia krotkę z obiektami, zamiast zwracać oryginalny słownik.
- `wypozycz()` i `zwroc()` nie zmieniają cudzego licznika, lecz korzystają z metod klasy `Ksiazka`.

**Uwaga o krotce:** nie daje ona pełnego zabezpieczenia przed zmianą obiektów książek. Zwracane są te same obiekty; ich publiczne metody nadal działają. Chronimy natomiast samą strukturę przechowywania katalogu.

## 15. Projekt — plik `main.py`

To punkt wejścia programu. Dla czytelności oddzielamy menu od reguł biblioteki. Uruchamiamy `main.py`, gdy wszystkie pliki leżą w jednym katalogu.

```python-run
from biblioteka import Biblioteka
from ksiazka import Ksiazka


def main():
    biblioteka = Biblioteka()
    biblioteka.dodaj(Ksiazka("K01", "Lalka", 2))
    biblioteka.dodaj(Ksiazka("K02", "Mały Książę", 1))

    while True:
        print("\n=== BIBLIOTEKA ===")
        print("1. Lista książek")
        print("2. Wypożycz")
        print("3. Zwróć")
        print("4. Zmień tytuł")
        print("0. Zakończ")
        wybor = input("Wybór: ").strip()

        try:
            if wybor == "1":
                for ksiazka in biblioteka.wszystkie():
                    print(ksiazka)
            elif wybor == "2":
                biblioteka.wypozycz(input("Kod książki: ").strip())
                print("Wypożyczono.")
            elif wybor == "3":
                biblioteka.zwroc(input("Kod książki: ").strip())
                print("Zwrócono.")
            elif wybor == "4":
                kod = input("Kod książki: ").strip()
                biblioteka.znajdz(kod).tytul = input("Nowy tytuł: ")
                print("Zmieniono tytuł.")
            elif wybor == "0":
                print("Do zobaczenia!")
                break
            else:
                print("Nieznana opcja.")
        except ValueError as blad:
            print(f"Błąd: {blad}")


if __name__ == "__main__":
    main()
```

**Przykładowa sesja:**

```text
=== BIBLIOTEKA ===
1. Lista książek
2. Wypożycz
3. Zwróć
4. Zmień tytuł
0. Zakończ
Wybór: 2
Kod książki: K02
Wypożyczono.

Wybór: 2
Kod książki: K02
Błąd: Brak wolnych egzemplarzy.
```

Tutaj `try` i `except ValueError` służą do **reakcji na błąd**, a nie do ukrywania problemów w metodach. Książka zgłasza niepoprawną operację, a menu wyświetla czytelny komunikat i pozwala wybrać kolejną opcję.

## 16. Projekt — plik `testy.py` i samodzielna kontrola poprawności

W poprzedniej lekcji poznaliśmy instrukcję `assert`. Teraz dodamy testy reguł, których naprawdę nie chcemy złamać.

```python-run
from ksiazka import Ksiazka
from biblioteka import Biblioteka


def oczekuj_value_error(dzialanie):
    try:
        dzialanie()
    except ValueError:
        return
    raise AssertionError("Oczekiwano wyjątku ValueError.")


def testuj():
    k = Ksiazka(" K01 ", " Lalka ", 2)
    assert k.kod == "K01"
    assert k.tytul == "Lalka"
    assert k.dostepne == 2
    k.wypozycz()
    assert k.dostepne == 1
    k.wypozycz()
    assert k.dostepne == 0
    oczekuj_value_error(k.wypozycz)
    assert k.dostepne == 0  # błąd nie zmienił stanu
    k.zwroc()
    assert k.dostepne == 1

    k.tytul = "Nowy tytuł"
    oczekuj_value_error(lambda: setattr(k, "tytul", "  "))
    assert k.tytul == "Nowy tytuł"
    oczekuj_value_error(lambda: Ksiazka("K03", "X", 0))
    oczekuj_value_error(lambda: Ksiazka("K03", "X", True))

    b = Biblioteka()
    b.dodaj(k)
    oczekuj_value_error(lambda: b.dodaj(Ksiazka("K01", "Inna", 1)))
    assert len(b.wszystkie()) == 1
    assert b.znajdz("K01") is k
    assert isinstance(b.wszystkie(), tuple)
    print("Testy projektu: OK")


if __name__ == "__main__":
    testuj()
```

Uruchom w terminalu, będąc w folderze projektu:

```bash
python testy.py
```

Oczekiwany wynik:

```text
Testy projektu: OK
```

Jeśli któryś warunek nie zostanie spełniony, pojawi się `AssertionError`. Pamiętaj: **`assert` służy tutaj do testów, nie do sprawdzania danych użytkownika w działającej aplikacji**. Python może wyłączyć instrukcje `assert` w trybie optymalizacji. Do walidacji używamy zwykłych `if` i `raise ValueError`.

**Eksperyment:** zmień w `ksiazka.py` warunek `if self.dostepne == 0:` na taki, który nigdy nie zgłasza wyjątku. Uruchom testy ponownie i sprawdź, który z nich wykryje problem. Później przywróć poprawny kod.

## 17. Typowe błędy i jak je rozpoznać

### Błąd A — setter wywołuje samego siebie

**Niepoprawny fragment (nie uruchamiaj jako rozwiązania):**

```python
@cena.setter
def cena(self, nowa):
    self.cena = nowa  # znów wywołuje ten sam setter!
```

**Poprawa:** po sprawdzeniu wartości zapisujemy ją w wewnętrznym atrybucie, np. `self._cena = nowa`. Błędna wersja może skończyć się `RecursionError`.

### Błąd B — próba przypisania do właściwości bez settera

Jeżeli klasa ma tylko `@property def dostepne(...)`, zapis `ksiazka.dostepne = 100` zgłosi `AttributeError`. To pożądany efekt: dostępność wynika z rzeczywistego stanu, nie z ręcznego przypisania.

### Błąd C — walidacja po zmianie stanu

Najpierw wykonanie wypłaty, a potem sprawdzanie salda jest niebezpieczne. **Najpierw kontrola, potem zmiana**.

### Błąd D — `_nazwa` traktowane jak hasło

Podkreślenie jest umową, nie technicznym zabezpieczeniem przed złośliwym kodem. Nie przechowuj poufnych sekretów z założeniem, że sam znak `_` je ukryje.

### Błąd E — getter zwraca oryginalną listę

Kod spoza klasy może ominąć walidację metod. Gdy chcesz udostępnić tylko podgląd struktury, rozważ zwrócenie krotki.

### Błąd F — klasa robi wszystko

Jeżeli metoda obiektu `Ksiazka` pyta przez `input()` o wybór menu, wyszukuje inne książki i zapisuje JSON, trudno ją testować i utrzymać. Podziel odpowiedzialności zgodnie z rolami obiektów.

## 18. Zadania do samodzielnego wykonania

**Zasady:** napisz każdy program w osobnym pliku `.py`. Najpierw przemyśl wymagania i przygotuj własny kod. Nie korzystaj z rozwiązań z rozdziału 20 przed ukończeniem zadań. W zadaniach pracujemy na zwykłych skończonych liczbach, o ile polecenie nie wskazuje inaczej.

### Zadanie 1 — Temperatura (łatwe)

Stwórz klasę `Temperatura` z właściwością `stopnie`, którą można odczytać i zmienić. Nie przyjmuj temperatur poniżej `-273.15`, wartości tekstowych ani `True` / `False`. Zmiana na wartość błędną ma rzucić `ValueError` i nie może nadpisywać poprzedniej temperatury.

Sprawdź temperaturę 20, następnie 24, a potem spróbuj ustawić -300. Po błędzie odczytaj wartość.

**Oczekiwany ostatni odczyt:** `24`.

### Zadanie 2 — Uczeń z listą ocen (łatwe)

Klasa `Uczen` ma przyjmować niepuste imię i przechowywać oceny 1–6. Udostępnij imię jako właściwość tylko do odczytu, a oceny jako **krotkę**. Oceny dodawaj wyłącznie metodą `dodaj_ocene()`; błędne oceny zgłaszają `ValueError` i nie zmieniają danych.

**Przykład:** uczeń Ola, ocena 5, próba dodania 7. Końcowe oceny: `(5,)`.

### Zadanie 3 — Cena produktu (łatwe)

Stwórz klasę `Produkt`. Cena jest podawana w groszach, ma być nieujemną liczbą całkowitą (nie `bool`). Utwórz właściwość `cena` z getterem i setterem. Spróbuj zmienić cenę z 350 na 420 groszy, a potem na -1.

**Oczekiwany stan końcowy:** 420 groszy.

### Zadanie 4 — Skarbonka (średnie)

Napisz klasę `Skarbonka` z saldem początkowym 0. Wpłaty i wypłaty obsługuj metodami. Kwoty są dodatnimi liczbami całkowitymi w groszach. Nie wolno wypłacić więcej niż dostępne saldo. Sprawdź wpłatę 1250 gr, wypłatę 300 gr i próbę wypłaty 1000 gr.

**Oczekiwane saldo końcowe:** 950 gr.

### Zadanie 5 — Prostokąt (średnie)

Zaprojektuj klasę `Prostokat` z właściwościami `szerokosc` i `wysokosc`. Obie wartości muszą być dodatnimi liczbami. Właściwość `pole` ma być obliczana na bieżąco i dostępna tylko do odczytu.

Dla prostokąta 3 × 4 pole to 12. Po zmianie szerokości na 5 pole powinno wynieść 20.

### Zadanie 6 — Konto punktowe (średnie)

Utwórz klasę `KontoPunktowe`, w której `punkty` można tylko odczytywać. Metody `dodaj()` i `wykorzystaj()` sprawdzają dodatnie całkowite wartości. Nie wolno wykorzystać więcej punktów, niż znajduje się na koncie.

**Przykład:** dodaj 12, wykorzystaj 7 → końcowo 5.

### Zadanie 7 — Magazyn (średnie)

Klasa `Magazyn` przechowuje nieujemny stan sztuk towaru. Zdefiniuj metody `przyjmij()` i `wydaj()` oraz właściwość tylko do odczytu `stan`. Każda operacja musi zachować poprawny stan magazynu. Sprawdź start 5, dostawę 3 i wydanie 6.

**Oczekiwany stan końcowy:** 2.

### Zadanie 8 — Lista zadań (trudniejsze)

Napisz klasę `ListaZadan`, która przechowuje zadania w wewnętrznej liście. Metoda `dodaj()` nie przyjmuje pustej nazwy, `zakoncz()` usuwa wskazane zadanie, a właściwość `zadania` udostępnia ich krotkę.

**Scenariusz:** dodaj „Nauka” i „Zakupy”, zakończ „Nauka” → pozostaje `('Zakupy',)`.

### Zadanie 9 — Bilet (trudniejsze)

Stwórz klasę `Bilet` z dodatnim numerem oraz stanem aktywności. Właściwość `aktywny` jest tylko do odczytu. Metoda `anuluj()` zmienia aktywny bilet na nieaktywny. Ponowne anulowanie ma wywołać `ValueError` bez zmian stanu.

**Wynik:** po pierwszym anulowaniu `False`, po próbie drugiego nadal `False`.

### Zadanie 10 — Rezerwacja miejsc (trudniejsze)

Zaprojektuj klasę `Rezerwacja`, która podczas tworzenia przyjmuje dodatnią liczbę miejsc. Metoda `zarezerwuj(numer)` rezerwuje wolne miejsce z prawidłowego zakresu. Metoda `anuluj(numer)` zwalnia zajęte miejsce. Właściwości `wolne` oraz `zajete` udostępniają odpowiednio liczbę wolnych miejsc i krotkę numerów zajętych miejsc.

Nie dopuszczaj do powtórnej rezerwacji, anulowania nieistniejącej rezerwacji ani numerów spoza sali.

**Przykład:** 3 miejsca, zarezerwuj 2 → `wolne == 2`; anuluj 2 → `wolne == 3`.

### Zadanie dodatkowe — Katalog książek

Utwórz klasę `Katalog` przechowującą kod → tytuł książki w prywatnym umownie słowniku. Dodawanie ma odrzucać puste nazwy i powtarzające się kody. Właściwość `kody` ma zwracać krotkę. Metoda `znajdz(kod)` ma zwracać tytuł albo zgłaszać `ValueError`.

Sprawdź, że próba dodania drugiej książki o tym samym kodzie nie nadpisuje pierwszej.

### Wzór testu do uzupełnienia (nie uruchamiaj przed napisaniem własnej klasy)

```python
# Napisz własną klasę Skarbonka, a następnie uzupełnij test.
# skarbonka = ...
# skarbonka.wplac(...)
# assert skarbonka.saldo == ...
```

## 19. Co wyświetli ten program?

**Najpierw zapisz odpowiedzi bez uruchamiania kodu.** Każdy fragment jest niezależnym programem. Kod w tym rozdziale ma znacznik `python`, a nie `python-run`, aby nie podpowiadać od razu wyniku.

### Pytanie 1 — Właściwość do odczytu

```python
class Licznik:
    def __init__(self):
        self._x = 1

    @property
    def x(self):
        return self._x

a = Licznik()
print(a.x)
```

### Pytanie 2 — Setter odrzuca zmianę

```python
class Cena:
    def __init__(self):
        self._grosze = 100

    @property
    def grosze(self):
        return self._grosze

    @grosze.setter
    def grosze(self, nowa):
        if nowa < 0:
            raise ValueError("Niepoprawna cena")
        self._grosze = nowa

c = Cena()
try:
    c.grosze = -1
except ValueError:
    print("Odrzucono")
print(c.grosze)
```

### Pytanie 3 — Pole bez nawiasów

```python
class Prostokat:
    def __init__(self, a, b):
        self._a = a
        self._b = b

    @property
    def pole(self):
        return self._a * self._b

r = Prostokat(3, 4)
print(r.pole)
```

### Pytanie 4 — Getter zwraca krotkę

```python
class Plan:
    def __init__(self):
        self._lista = ["A"]

    @property
    def zadania(self):
        return tuple(self._lista)

p = Plan()
wynik = p.zadania
print(type(wynik).__name__, len(wynik))
```

### Pytanie 5 — Właściwość bez settera

```python
class Punkt:
    def __init__(self):
        self._x = 5

    @property
    def x(self):
        return self._x

p = Punkt()
try:
    p.x = 8
except AttributeError:
    print("Tylko odczyt")
print(p.x)
```

### Pytanie 6 — Dwa niezależne obiekty

```python
class Skarbonka:
    def __init__(self):
        self._saldo = 0

    @property
    def saldo(self):
        return self._saldo

    def wplac(self, kwota):
        self._saldo += kwota

a = Skarbonka()
b = Skarbonka()
a.wplac(50)
print(a.saldo, b.saldo)
```

---

## 20. Rozwiązania zadań — zajrzyj dopiero po własnej próbie

W tej części gotowe rozwiązania wykorzystują `python-run`, ponieważ służą do porównania własnego kodu z działającym przykładem. Każdy fragment jest osobnym programem; można go uruchomić niezależnie od pozostałych. Jeśli twoje rozwiązanie wygląda inaczej, ale spełnia wszystkie wymagania i obsługuje błędy, **również może być poprawne**.

### Rozwiązanie 1 — Temperatura

Getter zwraca wartość, setter odrzuca temperaturę poniżej zera bezwzględnego. Nieudana zmiana nie nadpisuje poprzedniej wartości.

```python-run
class Temperatura:
    def __init__(self, stopnie):
        self._stopnie = 0
        self.stopnie = stopnie

    @property
    def stopnie(self):
        return self._stopnie

    @stopnie.setter
    def stopnie(self, wartosc):
        if not isinstance(wartosc, (int, float)) or isinstance(wartosc, bool) or wartosc < -273.15:
            raise ValueError("Nieprawidłowa temperatura.")
        self._stopnie = wartosc

t = Temperatura(20)
t.stopnie = 24
assert t.stopnie == 24
try:
    t.stopnie = -300
except ValueError:
    pass
assert t.stopnie == 24
print("Zadanie 1: OK")
```

### Rozwiązanie 2 — Uczeń

Lista jest przechowywana wewnętrznie, ale na zewnątrz widzimy krotkę. Oceny mogą być dodawane tylko przez metodę.

```python-run
class Uczen:
    def __init__(self, imie):
        if not isinstance(imie, str) or not imie.strip():
            raise ValueError("Imię nie może być puste.")
        self._imie = imie.strip()
        self._oceny = []

    @property
    def imie(self):
        return self._imie

    @property
    def oceny(self):
        return tuple(self._oceny)

    def dodaj_ocene(self, ocena):
        if type(ocena) is not int or not 1 <= ocena <= 6:
            raise ValueError("Ocena musi być liczbą 1–6.")
        self._oceny.append(ocena)

ola = Uczen(" Ola ")
ola.dodaj_ocene(5)
assert ola.imie == "Ola"
assert ola.oceny == (5,)
try:
    ola.dodaj_ocene(7)
except ValueError:
    pass
assert ola.oceny == (5,)
print("Zadanie 2: OK")
```

### Rozwiązanie 3 — Produkt

Cena w groszach przechodzi przez setter. Wartość `True` nie jest akceptowana jako liczba groszy.

```python-run
class Produkt:
    def __init__(self, nazwa, cena):
        self.nazwa = nazwa
        self._cena = 0
        self.cena = cena

    @property
    def cena(self):
        return self._cena

    @cena.setter
    def cena(self, wartosc):
        if type(wartosc) is not int or wartosc < 0:
            raise ValueError("Cena musi być nieujemną liczbą groszy.")
        self._cena = wartosc

produkt = Produkt("Długopis", 350)
produkt.cena = 420
assert produkt.cena == 420
try:
    produkt.cena = -1
except ValueError:
    pass
assert produkt.cena == 420
print("Zadanie 3: OK")
```

### Rozwiązanie 4 — Skarbonka

Saldo ma getter, ale żadnego settera. Reguły wpłaty i wypłaty znajdują się w metodach.

```python-run
class Skarbonka:
    def __init__(self):
        self._saldo = 0

    @property
    def saldo(self):
        return self._saldo

    def wplac(self, grosze):
        if type(grosze) is not int or grosze <= 0:
            raise ValueError("Nieprawidłowa wpłata.")
        self._saldo += grosze

    def wyplac(self, grosze):
        if type(grosze) is not int or grosze <= 0:
            raise ValueError("Nieprawidłowa wypłata.")
        if grosze > self._saldo:
            raise ValueError("Za mało środków.")
        self._saldo -= grosze

s = Skarbonka()
s.wplac(1250)
s.wyplac(300)
assert s.saldo == 950
try:
    s.wyplac(1000)
except ValueError:
    pass
assert s.saldo == 950
print("Zadanie 4: OK")
```

### Rozwiązanie 5 — Prostokąt

Pole jest wyliczane na podstawie aktualnej szerokości i wysokości, dlatego nie wymaga własnego atrybutu.

```python-run
class Prostokat:
    def __init__(self, szerokosc, wysokosc):
        self._szerokosc = 1
        self._wysokosc = 1
        self.szerokosc = szerokosc
        self.wysokosc = wysokosc

    @property
    def szerokosc(self):
        return self._szerokosc

    @szerokosc.setter
    def szerokosc(self, wartosc):
        if not isinstance(wartosc, (int, float)) or isinstance(wartosc, bool) or wartosc <= 0:
            raise ValueError("Szerokość musi być dodatnia.")
        self._szerokosc = wartosc

    @property
    def wysokosc(self):
        return self._wysokosc

    @wysokosc.setter
    def wysokosc(self, wartosc):
        if not isinstance(wartosc, (int, float)) or isinstance(wartosc, bool) or wartosc <= 0:
            raise ValueError("Wysokość musi być dodatnia.")
        self._wysokosc = wartosc

    @property
    def pole(self):
        return self.szerokosc * self.wysokosc

p = Prostokat(3, 4)
assert p.pole == 12
p.szerokosc = 5
assert p.pole == 20
print("Zadanie 5: OK")
```

### Rozwiązanie 6 — Konto punktowe

Nie udostępniamy bezpośredniego ustawiania punktów, bo ich zmiana ma określony sens: zdobycie lub wykorzystanie.

```python-run
class KontoPunktowe:
    def __init__(self):
        self._punkty = 0

    @property
    def punkty(self):
        return self._punkty

    def dodaj(self, ilosc):
        if type(ilosc) is not int or ilosc <= 0:
            raise ValueError("Podaj dodatnią liczbę punktów.")
        self._punkty += ilosc

    def wykorzystaj(self, ilosc):
        if type(ilosc) is not int or ilosc <= 0 or ilosc > self._punkty:
            raise ValueError("Nie można wykorzystać tylu punktów.")
        self._punkty -= ilosc

k = KontoPunktowe()
k.dodaj(12)
k.wykorzystaj(7)
assert k.punkty == 5
print("Zadanie 6: OK")
```

### Rozwiązanie 7 — Magazyn

Odrzucone wydanie większej liczby sztuk nie zmienia stanu magazynu.

```python-run
class Magazyn:
    def __init__(self, stan):
        if type(stan) is not int or stan < 0:
            raise ValueError("Stan początkowy jest nieprawidłowy.")
        self._stan = stan

    @property
    def stan(self):
        return self._stan

    def przyjmij(self, ilosc):
        if type(ilosc) is not int or ilosc <= 0:
            raise ValueError("Nieprawidłowa dostawa.")
        self._stan += ilosc

    def wydaj(self, ilosc):
        if type(ilosc) is not int or ilosc <= 0 or ilosc > self._stan:
            raise ValueError("Nie można wydać tylu sztuk.")
        self._stan -= ilosc

m = Magazyn(5)
m.przyjmij(3)
m.wydaj(6)
assert m.stan == 2
print("Zadanie 7: OK")
```

### Rozwiązanie 8 — Lista zadań

Krotka zwracana przez `zadania` nie pozwala dopisać nowego elementu do wewnętrznej listy.

```python-run
class ListaZadan:
    def __init__(self):
        self._zadania = []

    @property
    def zadania(self):
        return tuple(self._zadania)

    def dodaj(self, nazwa):
        if not isinstance(nazwa, str) or not nazwa.strip():
            raise ValueError("Nazwa zadania nie może być pusta.")
        self._zadania.append(nazwa.strip())

    def zakoncz(self, nazwa):
        if nazwa not in self._zadania:
            raise ValueError("Nie znaleziono zadania.")
        self._zadania.remove(nazwa)

plan = ListaZadan()
plan.dodaj("Nauka")
plan.dodaj("Zakupy")
plan.zakoncz("Nauka")
assert plan.zadania == ("Zakupy",)
print("Zadanie 8: OK")
```

### Rozwiązanie 9 — Bilet

Stan aktywności jest zmieniany wyłącznie przez metodę `anuluj()`; powtórna próba zgłasza wyjątek.

```python-run
class Bilet:
    def __init__(self, numer):
        if type(numer) is not int or numer <= 0:
            raise ValueError("Błędny numer biletu.")
        self._numer = numer
        self._aktywny = True

    @property
    def numer(self):
        return self._numer

    @property
    def aktywny(self):
        return self._aktywny

    def anuluj(self):
        if not self._aktywny:
            raise ValueError("Bilet został już anulowany.")
        self._aktywny = False

bilet = Bilet(7)
bilet.anuluj()
assert bilet.aktywny is False
try:
    bilet.anuluj()
except ValueError:
    pass
assert bilet.aktywny is False
print("Zadanie 9: OK")
```

### Rozwiązanie 10 — Rezerwacja

Dane zajętych miejsc przechowujemy w liście. Przed dopisaniem nowego numeru sprawdzamy, czy już się w niej znajduje. Getter zwraca posortowaną krotkę, aby kod zewnętrzny nie mógł dopisywać miejsc do oryginalnej listy.

```python-run
class Rezerwacja:
    def __init__(self, liczba_miejsc):
        if type(liczba_miejsc) is not int or liczba_miejsc <= 0:
            raise ValueError("Liczba miejsc musi być dodatnia.")
        self._liczba_miejsc = liczba_miejsc
        self._zajete = []

    @property
    def wolne(self):
        return self._liczba_miejsc - len(self._zajete)

    @property
    def zajete(self):
        return tuple(sorted(self._zajete))

    def zarezerwuj(self, numer):
        if type(numer) is not int or not 1 <= numer <= self._liczba_miejsc:
            raise ValueError("Nieprawidłowy numer miejsca.")
        if numer in self._zajete:
            raise ValueError("Miejsce zajęte.")
        self._zajete.append(numer)

    def anuluj(self, numer):
        if numer not in self._zajete:
            raise ValueError("Nie ma takiej rezerwacji.")
        self._zajete.remove(numer)

s = Rezerwacja(3)
s.zarezerwuj(2)
assert s.wolne == 2
assert s.zajete == (2,)
s.anuluj(2)
assert s.wolne == 3
print("Zadanie 10: OK")
```

### Rozwiązanie zadania dodatkowego — Katalog

Słownik jest ukryty za metodami `dodaj()` i `znajdz()`. Kody zwracamy jako krotkę, aby nie udostępniać wewnętrznego słownika do modyfikacji.

```python-run
class Katalog:
    def __init__(self):
        self._ksiazki = {}

    @property
    def kody(self):
        return tuple(self._ksiazki.keys())

    def dodaj(self, kod, tytul):
        if not isinstance(kod, str) or not kod.strip():
            raise ValueError("Kod nie może być pusty.")
        if not isinstance(tytul, str) or not tytul.strip():
            raise ValueError("Tytuł nie może być pusty.")
        kod = kod.strip()
        if kod in self._ksiazki:
            raise ValueError("Kod już istnieje.")
        self._ksiazki[kod] = tytul.strip()

    def znajdz(self, kod):
        if kod not in self._ksiazki:
            raise ValueError("Nie znaleziono książki.")
        return self._ksiazki[kod]

k = Katalog()
k.dodaj("01", "Lalka")
try:
    k.dodaj("01", "Inna")
except ValueError:
    pass
assert k.kody == ("01",)
assert k.znajdz("01") == "Lalka"
print("Zadanie dodatkowe: OK")
```

## 21. Odpowiedzi do pytań „Co wyświetli program?”

**Odpowiedź 1:**

```text
1
```

Właściwość `x` zwraca aktualne `_x`, początkowo 1.

**Odpowiedź 2:**

```text
Odrzucono
100
```

Setter zgłasza `ValueError` **przed** przypisaniem nowej wartości. Stara wartość 100 pozostaje zapisana.

**Odpowiedź 3:**

```text
12
```

`@property` pozwala używać `r.pole` bez nawiasów. Wynik to 3 × 4.

**Odpowiedź 4:**

```text
tuple 1
```

Getter zwraca krotkę z jednym elementem.

**Odpowiedź 5:**

```text
Tylko odczyt
5
```

Właściwość nie ma settera, więc przypisanie wywołuje `AttributeError`, a `_x` się nie zmienia.

**Odpowiedź 6:**

```text
50 0
```

Obiekty `a` i `b` posiadają osobne stany. Wpłata do `a` nie zmienia `b`.

## 22. Słowniczek pojęć

| Pojęcie | Znaczenie |
|---|---|
| Enkapsulacja | Projektowanie klasy tak, aby kontrolowała pracę ze swoim stanem. |
| Stan obiektu | Aktualne wartości atrybutów obiektu. |
| Niezmiennik | Reguła, która powinna być spełniona przed i po poprawnie wykonanej operacji. |
| Walidacja | Sprawdzanie, czy podana wartość spełnia wymagania. |
| Interfejs klasy | Publiczne właściwości i metody, z których korzysta inny kod. |
| `_nazwa` | Umowny atrybut wewnętrzny Pythona. |
| `__nazwa` | Nazwa podlegająca przekształceniu przez mechanizm *name mangling*. |
| `@property` | Dekorator udostępniający metodę jak właściwość. |
| Getter | Metoda odczytu wartości właściwości. |
| Setter | Metoda obsługująca przypisanie do właściwości. |
| `@nazwa.setter` | Dekorator określający setter wskazanej właściwości. |
| `raise ValueError` | Zgłoszenie wyjątku opisującego nieprawidłową wartość. |
| `AttributeError` | Wyjątek związany m.in. z niedozwolonym przypisaniem do właściwości bez settera. |
| Odpowiedzialność klasy | Konkretny zakres danych i operacji, za które odpowiada klasa. |
| `assert` | Prosta instrukcja do sprawdzania oczekiwanych warunków w testach. |

---

## 23. Podsumowanie i dalszy plan

Po tej lekcji powinieneś rozumieć, że **dobrze zaprojektowana klasa pilnuje poprawności swojego stanu**. Python nie wymaga całkowitego ukrycia atrybutów, ale pozwala stworzyć czytelny interfejs: właściwości do odczytu i prostej zmiany oraz metody wykonujące ważniejsze operacje.

Przypomnij sobie pięć zasad:

1. Waliduj dane przed zapisaniem niepoprawnej wartości.
2. Przy zmianie stanu najpierw sprawdź wszystkie warunki.
3. Atrybut `_wewnetrzny` jest umową — nie barierą bezpieczeństwa.
4. Używaj `@property` dla właściwości i metod dla działań.
5. Pisz testy sprawdzające, że odrzucone operacje pozostawiają stan bez zmian.

### Sprawdź, czy możesz przejść dalej

Napisz bez podglądania rozwiązania klasę `LicznikOsob` z liczbą początkową 0, właściwością tylko do odczytu `liczba` oraz metodami `wejscie()` i `wyjscie()`. `wyjscie()` nie może zmniejszyć wartości poniżej 0. Przetestuj, czy próba wyjścia z pustego pomieszczenia zgłasza `ValueError` i nie zmienia licznika.

Jeśli potrafisz uzasadnić, dlaczego `liczba` nie ma settera, rozumiesz główną ideę enkapsulacji.

### Co dalej? — Lekcja 4 (14)

W kolejnej lekcji poznamy **dziedziczenie i polimorfizm**. Zobaczymy, kiedy kilka klas może współdzielić zachowanie i dlaczego nie każdą podobną klasę warto łączyć dziedziczeniem.

**Plan Poziomu II:** zamierzamy zamknąć go w **7 lekcjach (11–17)**, zamiast dziesięciu. Ostatnia będzie projektem zaliczeniowym i powtórką, a poziom III pozostawimy na bardziej zaawansowane tematy.

---

*Materiał szkoleniowy — Python w praktyce, Poziom II, Lekcja 3 (13). Przykłady, projekt biblioteki i rozwiązania znajdują się także w archiwum ZIP.*
