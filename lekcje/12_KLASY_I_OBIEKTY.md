# Python w praktyce — Poziom II — Lekcja 2 (12)

**Poziom:** średniozaawansowany — poziom II  
**Temat:** programowanie obiektowe — klasy, obiekty, atrybuty i metody  
**Czas:** około 60–90 minut (teoria i podstawowe ćwiczenia; projekt i trudniejsze zadania mogą wymagać dodatkowego spotkania)  
**Potrzebujesz:** Pythona 3 oraz edytora, np. Thonny lub Visual Studio Code.

> **Jak pracować z lekcją?** Uruchamiaj przykłady pojedynczo. Zmieniaj jedną wartość naraz i przewiduj wynik przed uruchomieniem. W projekcie wieloplikowym utwórz wszystkie pliki w jednym folderze i uruchom wskazany plik startowy. Znacznik `python-run` oznacza kod przeznaczony do podglądu lub uruchomienia; przykłady wieloplikowe wymagają jednak dostępu do pozostałych plików. Gotowe programy znajdziesz w ZIP. Rozwiązania przeczytaj dopiero po własnej próbie.

## Czego nauczysz się w tej lekcji?

- rozumieć różnicę pomiędzy klasą a obiektem;
- tworzyć klasy za pomocą `class` i inicjalizować obiekty przez `__init__`;
- wyjaśniać, czym jest `self` i dlaczego zapisujemy `self.nazwa`;
- odróżniać atrybuty od metod, parametry od argumentów, zwracanie od wyświetlania;
- tworzyć wiele niezależnych obiektów jednej klasy;
- przechowywać obiekty w listach i łączyć je w większe struktury;
- rozpoznawać typowe błędy i testować metody przez `assert`;
- stworzyć małą aplikację biblioteczną podzieloną na moduły.

---

## 1. Przypomnienie z poprzedniej lekcji

W lekcji 11 podzieliliśmy program na pliki. Funkcje z jednego modułu wywoływaliśmy w innym przez `import`. Własne funkcje, słowniki i listy już znamy. Dzisiaj nie porzucamy tych narzędzi: uczymy się jeszcze jednego sposobu organizacji danych i operacji na nich.

Wyobraź sobie szkolny dziennik. Dane ucznia można zapisać w słowniku, a obliczanie średniej powierzyć funkcji.

```python-run
def srednia(uczen):
    oceny = uczen["oceny"]
    if not oceny:
        return None
    return sum(oceny) / len(oceny)

ola = {"imie": "Ola", "oceny": [4, 5, 6]}
jan = {"imie": "Jan", "oceny": [3, 4]}
print(srednia(ola))
print(srednia(jan))
```

**Przykładowy wynik:**

```text
5.0
3.5
```

Funkcja potrzebuje słownika, aby wiedzieć, którego ucznia dotyczy obliczenie. To poprawny kod. Problem pojawia się, gdy w większym projekcie wiele funkcji musi przestrzegać tej samej struktury danych i tych samych zasad. Możemy wtedy zamknąć dane ucznia oraz związane z nimi operacje w jednym rodzaju obiektu.

## 2. Co to jest programowanie obiektowe?

**Klasa** opisuje, jakie dane i zachowania mają obiekty danego rodzaju. **Obiekt** jest konkretnym egzemplarzem klasy, utworzonym podczas wykonywania programu. Inna nazwa egzemplarza to instancja.

Wyobraź sobie formularz karty bibliotecznej. Pusty wzór mówi, gdzie umieścić imię i numer czytelnika. Wypełnione karty Oli i Jana mają ten sam układ, ale różne dane. Klasa przypomina wzór, a obiekty — poszczególne wypełnione karty.

| Pojęcie | Przykład | Co oznacza? |
|---|---|---|
| Klasa | `Uczen` | Opis rodzaju obiektu |
| Obiekt | `ola` | Konkretny uczeń |
| Atrybut | `ola.imie` | Dane należące do obiektu |
| Metoda | `ola.przedstaw_sie()` | Zachowanie obiektu |

Klasa nie jest listą wszystkich utworzonych obiektów. Jeśli zechcemy przechowywać wszystkich uczniów, sami utworzymy listę. Sama definicja klasy nie tworzy też automatycznie ucznia.

## 3. Pierwsza klasa i pierwszy obiekt

Na początek nie potrzebujemy żadnych dodatkowych bibliotek. Spójrz na najkrótszy przykład:

```python-run
class Uczen:
    pass

ola = Uczen()
ola.imie = "Ola"
print(ola.imie)
```

**Przykładowy wynik:**

```text
Ola
```

- `class Uczen:` rozpoczyna definicję klasy. Dwukropek i wcięcie wyznaczają jej blok.
- `pass` oznacza „nic nie rób”. Python wymaga przynajmniej jednej instrukcji w bloku, więc używamy `pass` w pustej klasie.
- `Uczen()` tworzy obiekt. Zmienna `ola` wskazuje na ten obiekt.
- `ola.imie = "Ola"` ręcznie dodaje mu atrybut.
- `print(ola.imie)` odczytuje jego wartość.

Zgodnie z konwencją nazwy klas zapisujemy w stylu `Uczen` lub `KontoBankowe` (wielka litera na początku każdego słowa). Zmienne i metody zapisujemy np. `moj_uczen`, `dodaj_ocene`.

Ręczne uzupełnianie każdego atrybutu nie jest wygodne. Co jeśli zapomnimy nadać imię? W następnej części nauczymy się przygotowywać dane już podczas tworzenia obiektu.

## 4. `__init__` — jak obiekt otrzymuje swoje dane?

`__init__` jest specjalną metodą uruchamianą automatycznie przy normalnym tworzeniu instancji. Ściśle mówiąc, inicjalizuje już utworzony obiekt (często potocznie nazywa się ją konstruktorem). Na tym etapie nie musimy poznawać mechanizmu tworzącego obiekt przed inicjalizacją.

```python-run
class Uczen:
    def __init__(self, imie, wiek):
        self.imie = imie
        self.wiek = wiek

ola = Uczen("Ola", 16)
jan = Uczen("Jan", 17)

print(ola.imie, ola.wiek)
print(jan.imie, jan.wiek)
```

**Przykładowy wynik:**

```text
Ola 16
Jan 17
```

Prześledźmy pierwsze wywołanie `Uczen("Ola", 16)`:

| Krok | Co dzieje się w programie? |
|---|---|
| 1 | Python tworzy nowy obiekt klasy `Uczen`. |
| 2 | Wywołuje `__init__` z tym obiektem jako `self`. |
| 3 | Parametr `imie` otrzymuje tekst `"Ola"`. |
| 4 | Parametr `wiek` otrzymuje liczbę `16`. |
| 5 | Instrukcje z `self` zapisują obie wartości w obiekcie. |
| 6 | Zmienna `ola` zaczyna wskazywać na gotowy obiekt. |

Drugie wywołanie wykonuje te same kroki dla osobnego obiektu. Nie trzeba pisać klasy po raz drugi.

**Uwaga:** nazwa `__init__` ma po dwa podkreślenia z każdej strony. Nie pisz `init` ani `_init_`. Metoda `__init__` nie zwraca gotowego obiektu przez `return`. Powinna kończyć się bez zwracania wartości (lub zwracać `None`).

## 5. `self` — najważniejsze nowe pojęcie

`self` oznacza obiekt, którego dotyczy aktualnie wykonywana metoda. Nie jest słowem kluczowym Pythona, ale jest przyjętą, powszechną nazwą pierwszego parametru metody instancji.

| Zapis | Znaczenie |
|---|---|
| `imie` | Lokalny parametr lub zmienna metody |
| `self.imie` | Atrybut konkretnego obiektu |
| `self.imie = imie` | Zapis wartości parametru do obiektu |

Przykład z wartościami: gdy tworzymy `Uczen("Ola", 16)`, prawa strona `imie` ma wartość `"Ola"`. Lewa strona `self.imie` wskazuje miejsce, gdzie ją zapisujemy. Nazwy nie muszą być takie same: `self.imie = podane_imie` również byłoby poprawne, gdyby parametr nazywał się `podane_imie`.

```python-run
class Uczen:
    def __init__(self, imie):
        self.imie = imie

    def przedstaw_sie(self):
        print(f"Mam na imię {self.imie}.")

ola = Uczen("Ola")
jan = Uczen("Jan")
ola.przedstaw_sie()
jan.przedstaw_sie()
```

**Przykładowy wynik:**

```text
Mam na imię Ola.
Mam na imię Jan.
```

Dlaczego metoda nie przyjmuje imienia jako argumentu? Ponieważ ma już dostęp do danych obiektu przez `self`. Przy `ola.przedstaw_sie()` Python automatycznie wiąże `self` z obiektem Oli. Można to zrozumieć jako wywołanie `Uczen.przedstaw_sie(ola)`, chociaż w zwykłym kodzie stosujemy wygodniejszą pierwszą postać.

Nie przekazujemy `self` ręcznie w `ola.przedstaw_sie()`. Jeśli metoda ma dodatkowy parametr, podajemy tylko odpowiadający mu argument.

## 6. Metody — zachowanie obiektu

Metoda przypomina funkcję poznaną na poziomie I, ale jest zdefiniowana wewnątrz klasy. Metody instancji otrzymują obiekt jako pierwszy argument. Mogą odczytać jego stan albo go zmienić.

```python-run
class Licznik:
    def __init__(self):
        self.wartosc = 0

    def zwieksz(self, o_ile=1):
        self.wartosc += o_ile

    def pobierz(self):
        return self.wartosc

licznik = Licznik()
licznik.zwieksz()
licznik.zwieksz(4)
wynik = licznik.pobierz()
print(wynik)
```

**Przykładowy wynik:**

```text
5
```

`zwieksz()` zmienia stan, a `pobierz()` zwraca stan. Pierwsze wywołanie korzysta z domyślnej wartości `1`, następne z argumentu `4`. Stan przechodzi przez wartości 0, 1, 5. `return` oddaje liczbę; `print(wynik)` ją pokazuje. W metodzie `zwieksz()` nie potrzeba `return`, bo jej zadaniem jest zmiana stanu, nie obliczenie wyniku dla wywołującego.

### Atrybut czy metoda?

`licznik.wartosc` jest liczbą. `licznik.pobierz()` wywołuje metodę. Zapis `licznik.pobierz` bez nawiasów odwołuje się do samej metody, ale jej nie uruchamia. Natomiast `licznik.wartosc()` byłoby próbą wywołania liczby jak funkcji i spowodowałoby `TypeError`.

## 7. Każdy obiekt ma własny stan

Zobacz, co stanie się, gdy utworzymy dwa liczniki. Spróbuj przewidzieć wynik przed uruchomieniem.

```python-run
class Licznik:
    def __init__(self):
        self.wartosc = 0

    def zwieksz(self):
        self.wartosc += 1

pierwszy = Licznik()
drugi = Licznik()
pierwszy.zwieksz()
pierwszy.zwieksz()
drugi.zwieksz()
print(pierwszy.wartosc)
print(drugi.wartosc)
```

**Przykładowy wynik:**

```text
2
1
```

Każde wywołanie `Licznik()` tworzy nową instancję. Zmiana pierwszego licznika nie wpływa na drugi. Ale przypisanie istniejącego obiektu do innej zmiennej nie tworzy kopii.

```python-run
class Licznik:
    def __init__(self):
        self.wartosc = 0

a = Licznik()
b = a
b.wartosc = 7
print(a.wartosc)
print(a is b)
```

**Przykładowy wynik:**

```text
7
True
```

`b = a` oznacza, że obie zmienne wskazują ten sam obiekt. Operator `is` sprawdza tożsamość obiektu (nie to samo co porównanie wartości przez `==`). Jeśli potrzebujemy niezależnego licznika, tworzymy go przez `Licznik()`.

## 8. Atrybut instancji a atrybut klasy

Atrybut zapisany w `__init__` jako `self.nazwa` należy do konkretnego obiektu. Atrybut zdefiniowany bezpośrednio w klasie jest dostępny przez klasę i jej instancje, o ile nie został przesłonięty atrybutem instancji.

```python-run
class Uczen:
    szkola = "Liceum"

    def __init__(self, imie):
        self.imie = imie

ola = Uczen("Ola")
jan = Uczen("Jan")
print(ola.szkola, jan.szkola)
Uczen.szkola = "Technikum"
print(ola.szkola, jan.szkola)
ola.szkola = "Inna szkoła"
print(ola.szkola, jan.szkola)
```

**Przykładowy wynik:**

```text
Liceum Liceum
Technikum Technikum
Inna szkoła Technikum
```

Zmiana `Uczen.szkola` wpływa na odczyt obu instancji. Przypisanie `ola.szkola` tworzy własny atrybut Oli, nie zmieniając atrybutu klasy. Na razie korzystaj głównie z atrybutów instancji dla danych konkretnego obiektu.

### Pułapka: wspólna lista

Poniższy przykład jest poprawny składniowo, ale celowo przedstawia zły projekt, jeśli oceny powinny być osobne.

```python-run
class Uczen:
    oceny = []

ola = Uczen()
jan = Uczen()
ola.oceny.append(5)
print(jan.oceny)
```

**Przykładowy wynik:**

```text
[5]
```

Obie instancje odczytują tę samą listę należącą do klasy. `append()` modyfikuje ją, nie tworzy osobnej listy. Rozwiązanie: utwórz pustą listę w `__init__`, aby każde wywołanie otrzymywało własną listę.

```python-run
class Uczen:
    def __init__(self):
        self.oceny = []

ola = Uczen()
jan = Uczen()
ola.oceny.append(5)
print(ola.oceny)
print(jan.oceny)
```

**Przykładowy wynik:**

```text
[5]
[]
```

## 9. Stan obiektu i sprawdzanie danych

Klasa może pilnować reguł dotyczących swoich danych. Przykład: ocena musi być liczbą całkowitą od 1 do 6. Zamiast dopisywać wartości do listy bez żadnej kontroli, utworzymy metodę, która je sprawdzi.

```python-run
class Uczen:
    def __init__(self, imie):
        self.imie = imie
        self.oceny = []

    def dodaj_ocene(self, ocena):
        if type(ocena) is not int or not 1 <= ocena <= 6:
            raise ValueError("Ocena musi być liczbą całkowitą od 1 do 6.")
        self.oceny.append(ocena)

    def srednia(self):
        if not self.oceny:
            return None
        return sum(self.oceny) / len(self.oceny)

ola = Uczen("Ola")
print(ola.srednia())
ola.dodaj_ocene(4)
ola.dodaj_ocene(6)
print(ola.srednia())

try:
    ola.dodaj_ocene(9)
except ValueError as blad:
    print(blad)
print(ola.oceny)
```

**Przykładowy wynik:**

```text
None
5.0
Ocena musi być liczbą całkowitą od 1 do 6.
[4, 6]
```

### Co i dlaczego?

- `type(ocena) is not int` odrzuca wartości innych typów, także `True` i `False`. Jest to celowo ścisła reguła dla tego przykładu.
- `not 1 <= ocena <= 6` sprawdza, czy liczba nie mieści się w zakresie. `or` sprawia, że przy nieprawidłowym typie drugie sprawdzenie nie jest wykonywane.
- `raise ValueError(...)` przerywa metodę przed `append()`. Dzięki temu błędna ocena nie trafia na listę.
- Pusta lista nie ma średniej: zwracamy `None`, a nie zero. Zero nie jest tu oceną ani poprawnie obliczoną średnią.
- Program wywołujący decyduje, jak zareagować na wyjątek. Klasa sama nie pyta użytkownika o poprawkę.

Warto odczytywać i zmieniać dane przez uzgodnione metody, jeśli to pomaga utrzymać poprawny stan. W Pythonie zwykły atrybut pozostaje dostępny z zewnątrz, więc `ola.oceny.append(99)` nadal byłoby możliwe — to omija nasze zasady. Nie jest to zabezpieczenie przed celowym dostępem do danych. Konwencję `_nazwa` oraz właściwości poznamy później.

## 10. Obiekty w listach i współpraca obiektów

Lista może przechowywać liczby, napisy, słowniki, ale także obiekty własnych klas. W pętli `for` otrzymujemy po kolei każdy z tych obiektów.

```python-run
class Produkt:
    def __init__(self, nazwa, cena_grosze):
        self.nazwa = nazwa
        self.cena_grosze = cena_grosze

produkty = [Produkt("Zeszyt", 550), Produkt("Długopis", 300)]
suma_groszy = 0
for produkt in produkty:
    print(f"{produkt.nazwa}: {produkt.cena_grosze / 100:.2f} zł")
    suma_groszy += produkt.cena_grosze
print(f"Razem: {suma_groszy / 100:.2f} zł")
```

**Przykładowy wynik:**

```text
Zeszyt: 5.50 zł
Długopis: 3.00 zł
Razem: 8.50 zł
```

W przykładach pieniężnych przechowujemy kwoty jako całkowitą liczbę groszy, aby unikać niedokładności obliczeń na liczbach zmiennoprzecinkowych. Tutaj dzielimy przez 100 wyłącznie na potrzeby wyświetlenia niewielkich kwot.

Możemy także utworzyć obiekt, który przechowuje inne obiekty. Taka współpraca jest podstawą kompozycji. Przykładowo biblioteka ma listę książek, a każda książka ma własny tytuł i stan dostępności. Nie trzeba znać dziedziczenia, aby połączyć te klasy.

## 11. `__str__` — czytelny opis obiektu

Zwykłe `print(obiekt)` bez własnej metody opisu często pokazuje techniczny tekst, a nie dane, których oczekujemy. Specjalna metoda `__str__` pozwala zwrócić opis przeznaczony dla człowieka.

```python-run
class Ksiazka:
    def __init__(self, tytul, autor):
        self.tytul = tytul
        self.autor = autor

    def __str__(self):
        return f"{self.tytul} — {self.autor}"

ksiazka = Ksiazka("Lalka", "Bolesław Prus")
print(ksiazka)
print(str(ksiazka))
```

**Przykładowy wynik:**

```text
Lalka — Bolesław Prus
Lalka — Bolesław Prus
```

`__str__` musi zwracać napis (`str`). Nie powinien sam wypisywać go przez `print()`. Nie zmienia to danych obiektu: określa jedynie reprezentację używaną m.in. przez `str()` i `print()`.

## 12. Testy metod i typowe błędy

W lekcji 11 poznaliśmy `assert`. Teraz sprawdzimy stan obiektu przed zmianą i po zmianie.

```python-run
class Licznik:
    def __init__(self):
        self.wartosc = 0

    def zwieksz(self):
        self.wartosc += 1

a = Licznik()
b = Licznik()
assert a.wartosc == 0
a.zwieksz()
assert a.wartosc == 1
assert b.wartosc == 0
print("Testy zakończone poprawnie.")
```

**Przykładowy wynik:**

```text
Testy zakończone poprawnie.
```

Testy uruchamiaj w normalnym trybie Pythona, bez `-O`, ponieważ opcja optymalizacji może pominąć instrukcje `assert`. Do walidacji danych programu używamy warunków i wyjątków, nie `assert`.

| Błąd | Przyczyna | Co poprawić? |
|---|---|---|
| `TypeError` podczas `Uczen("Ola")` | Za mało argumentów w stosunku do `__init__` | Sprawdź parametry, nie doliczaj ręcznie `self` |
| `AttributeError` przy `ola.imie` | Atrybut nie istnieje albo jest literówka | Sprawdź `self.imie = imie` |
| `TypeError` przy wywołaniu metody | Brak parametru `self` w jej definicji | Dodaj `self` jako pierwszy parametr |
| Brak zmiany stanu | Zmieniono lokalną zmienną zamiast atrybutu | Użyj `self.wartosc` |
| Nieoczekiwana wspólna lista | Lista zdefiniowana w klasie, a nie w `__init__` | Twórz listę w każdej instancji |
| Metoda nic nie robi | Zabrakło nawiasów przy wywołaniu | Użyj np. `obiekt.pokaz()` |
| `TypeError` przy `print(obiekt)` | `__str__` nie zwraca tekstu | Użyj `return` z napisem |

Jeżeli zapomnisz `self` w definicji metody, Python wciąż będzie próbował przekazać obiekt podczas wywołania przez instancję. Dlatego liczba argumentów będzie niezgodna. Nie rozwiązuj tego błędu przez dodawanie przypadkowych argumentów w miejscu wywołania.

---

## 13. Projekt główny — mała biblioteka szkolna

Tym razem zbudujemy program, który pozwala dodać książkę, wyświetlić katalog, wypożyczyć i zwrócić książkę. Każdy egzemplarz ma unikalny numer, tytuł i stan dostępności. Dwie książki mogą mieć identyczny tytuł, jeśli mają różne numery.

Dla skupienia się na klasach przechowujemy dane w pamięci. Po zamknięciu programu katalog znika — zapis JSON połączymy z obiektami w późniejszej lekcji. Nie tworzymy kont czytelników ani terminów zwrotu.

```text
biblioteka/
├── ksiazka.py      # dane i stan pojedynczego egzemplarza
├── biblioteka.py  # katalog i operacje na książkach
├── main.py        # menu i komunikacja z użytkownikiem
└── testy.py       # automatyczne testy klas
```

Kolejność pracy: najpierw pojedyncza książka, następnie katalog, później menu. Każdy plik zapisz w tym samym folderze. Własny mechanizm `python-run` może nie udostępniać plików sąsiednich, dlatego cały projekt uruchom z folderu w archiwum.

### Krok 1. Plik `ksiazka.py`

```python-run
class Ksiazka:
    def __init__(self, numer, tytul):
        if not numer.strip() or not tytul.strip():
            raise ValueError("Numer i tytuł nie mogą być puste.")
        self.numer = numer.strip()
        self.tytul = tytul.strip()
        self.wypozyczona = False

    def wypozycz(self):
        if self.wypozyczona:
            raise ValueError("Książka jest już wypożyczona.")
        self.wypozyczona = True

    def zwroc(self):
        if not self.wypozyczona:
            raise ValueError("Książka nie była wypożyczona.")
        self.wypozyczona = False

    def __str__(self):
        if self.wypozyczona:
            stan = "wypożyczona"
        else:
            stan = "dostępna"
        return f"{self.numer}: {self.tytul} ({stan})"
```

Numer jest napisem, aby zachować np. `001`. `strip()` usuwa spacje na brzegach. Zakładamy, że numer i tytuł są tekstem — właśnie takie dane zwraca `input()`. Nowa książka zawsze zaczyna jako dostępna. Metody odrzucają niepoprawne kolejne operacje, zanim zmienią stan.

### Krok 2. Plik `biblioteka.py`

```python-run
class Biblioteka:
    def __init__(self):
        self.ksiazki = []

    def znajdz(self, numer):
        for ksiazka in self.ksiazki:
            if ksiazka.numer == numer.strip():
                return ksiazka
        return None

    def dodaj(self, ksiazka):
        if self.znajdz(ksiazka.numer) is not None:
            raise ValueError("Ten numer już istnieje.")
        self.ksiazki.append(ksiazka)

    def wypozycz(self, numer):
        ksiazka = self.znajdz(numer)
        if ksiazka is None:
            raise ValueError("Nie znaleziono książki.")
        ksiazka.wypozycz()

    def zwroc(self, numer):
        ksiazka = self.znajdz(numer)
        if ksiazka is None:
            raise ValueError("Nie znaleziono książki.")
        ksiazka.zwroc()
```

`znajdz()` zwraca obiekt, a nie jego kopię ani sam tytuł. Dlatego wywołanie `ksiazka.wypozycz()` zmienia stan egzemplarza przechowywanego w katalogu. Jeżeli obiektu nie ma, otrzymujemy `None`. Sprawdzamy to, zanim spróbujemy wywołać metodę. `dodaj()` przyjmuje obiekt książki, kontroluje numer i w razie sukcesu dodaje go do listy. Biblioteka nie powtarza reguł wypożyczania, ponieważ zna je klasa `Ksiazka`.

### Krok 3. Plik `main.py`

```python-run
from ksiazka import Ksiazka
from biblioteka import Biblioteka

def main():
    katalog = Biblioteka()
    while True:
        print("\n=== BIBLIOTEKA ===")
        print("1. Dodaj książkę")
        print("2. Pokaż katalog")
        print("3. Wypożycz")
        print("4. Zwróć")
        print("5. Zakończ")
        wybor = input("Wybór: ").strip()

        try:
            if wybor == "1":
                numer = input("Numer: ")
                tytul = input("Tytuł: ")
                katalog.dodaj(Ksiazka(numer, tytul))
                print("Dodano książkę.")
            elif wybor == "2":
                if not katalog.ksiazki:
                    print("Katalog jest pusty.")
                for ksiazka in katalog.ksiazki:
                    print(ksiazka)
            elif wybor == "3":
                katalog.wypozycz(input("Numer: "))
                print("Wypożyczono.")
            elif wybor == "4":
                katalog.zwroc(input("Numer: "))
                print("Zwrócono.")
            elif wybor == "5":
                break
            else:
                print("Nieznana opcja.")
        except ValueError as blad:
            print(f"Błąd: {blad}")

if __name__ == "__main__":
    main()
```

`main()` odpowiada tylko za kontakt z użytkownikiem. Tworzy jedną bibliotekę przed pętlą, dzięki czemu katalog nie znika po każdym wybraniu opcji. `try` obejmuje operacje menu, a `except ValueError` obsługuje przewidziane nieprawidłowe dane i operacje. Nie wyciszamy wszystkich wyjątków. Guard `if __name__ == "__main__":` zapobiega uruchomieniu menu przy zwykłym imporcie.

### Krok 4. Plik `testy.py`

```python-run
from ksiazka import Ksiazka
from biblioteka import Biblioteka

def test_biblioteki():
    katalog = Biblioteka()
    ksiazka = Ksiazka("001", "Lalka")
    druga = Ksiazka("002", "Lalka")
    katalog.dodaj(ksiazka)
    katalog.dodaj(druga)
    assert katalog.znajdz("001") is ksiazka
    assert katalog.znajdz("999") is None
    assert not Biblioteka().ksiazki
    katalog.wypozycz("001")
    assert ksiazka.wypozyczona
    assert not druga.wypozyczona
    try:
        katalog.wypozycz("001")
    except ValueError:
        pass
    else:
        raise AssertionError("Drugie wypożyczenie powinno się nie udać.")
    katalog.zwroc("001")
    assert not ksiazka.wypozyczona
    try:
        katalog.dodaj(Ksiazka("001", "Inny tytuł"))
    except ValueError:
        pass
    else:
        raise AssertionError("Powtórzony numer powinien zostać odrzucony.")
    assert len(katalog.ksiazki) == 2
    print("Testy biblioteki zakończone poprawnie.")

if __name__ == "__main__":
    test_biblioteki()
```

W testach nie naciskamy opcji menu: wywołujemy bezpośrednio metody. Sprawdzenie `is ksiazka` potwierdza, że wyszukiwanie oddało ten sam obiekt. Blok `else` po `try/except` zgłasza błąd testu, jeśli oczekiwany wyjątek nie wystąpił.

### Krok 5. Uruchomienie i test ręczny

Otwórz `main.py` w Thonny i naciśnij F5 albo przejdź w terminalu do folderu projektu:

```bash
python main.py
python testy.py
```

Na systemach, na których polecenie `python` nie istnieje, użyj `python3`. Polecenia wykonaj kolejno: zakończ menu opcją 5, a następnie uruchom testy.

```text
Wybór: 1
Numer: 001
Tytuł: Lalka
Dodano książkę.

Wybór: 3
Numer: 001
Wypożyczono.

Wybór: 2
001: Lalka (wypożyczona)

Wybór: 4
Numer: 001
Zwrócono.
```

Wydruk skrócono do najważniejszych komunikatów (menu pojawia się w każdej iteracji). Spróbuj dodać drugą książkę z tym samym tytułem, ale innym numerem. Wypożycz jedną z nich i sprawdź, czy druga pozostaje dostępna. Następnie spróbuj wypożyczyć tę samą książkę ponownie.

## 14. Dobre nawyki i pytania kontrolne

- Klasa powinna oznaczać spójne pojęcie, a metoda wykonywać określone zadanie. Nie przenoś całego programu do jednej klasy tylko dlatego, że poznaliśmy `class`.
- Używaj nazw opisujących rolę; `self.tytul` mówi więcej niż `self.x`.
- Dane konkretnego obiektu inicjalizuj w `__init__`. Unikaj współdzielonych zmiennych list i słowników na poziomie klasy, jeśli nie jest to zamierzone.
- W miarę możliwości oddzielaj obliczenia i reguły od `input()` i `print()`. To upraszcza testowanie.
- W nowych metodach sprawdzaj warunki przed zmianą stanu. Przy większym projekcie ograniczymy bezpośrednią zmianę atrybutów z zewnątrz.

Zanim przejdziesz do zadań, odpowiedz własnymi słowami: czym różni się klasa od obiektu? Dlaczego `self` nie jest podawane ręcznie? Co robi `__init__`? Dlaczego dwie instancje powinny mieć własne listy? Czy metoda musi zwracać wynik? Odpowiedzi znajdziesz w rozdziale ze słowniczkiem i podsumowaniem.

## 15. Zadania do samodzielnego wykonania

Każde zadanie wykonaj w osobnym pliku. Zadania 1–3 możesz rozwiązać zaraz po części o `self`; 4–7 po poznaniu metod, a 8–10 po projekcie. Nie musisz używać `input()`, o ile zadanie tego nie wymaga. Ważniejsza jest poprawna klasa niż wygląd programu.

### Zadanie 1 — Karta ucznia — podstawowe

Utwórz klasę `Uczen` z atrybutami `imie` i `klasa_szkolna`. Utwórz Olę z klasy 2A oraz Jana z 3B. Metoda `opis()` powinna zwracać informację w formie `Ola — 2A`. Wyświetl obydwa opisy.

**Przykładowy wynik:**

```text
Ola — 2A
Jan — 3B
```

**Podpowiedź:** Dwa wywołania klasy tworzą dwa obiekty.

### Zadanie 2 — Prostokąt — podstawowe

Napisz klasę `Prostokat` przechowującą szerokość i wysokość. Metody `pole()` i `obwod()` mają zwracać wyniki. Sprawdź prostokąt 4 × 3.

**Przykładowy wynik:**

```text
12
14
```

**Podpowiedź:** Pole to iloczyn boków; obwód to dwa razy ich suma.

### Zadanie 3 — Termometr — podstawowe

Zdefiniuj klasę `Termometr` z temperaturą w stopniach Celsjusza. Metoda `ustaw()` ma zmieniać temperaturę, a `fahrenheit()` zwracać przeliczoną wartość. Sprawdź 0°C oraz 100°C.

**Przykładowy wynik:**

```text
32.0
212.0
```

**Podpowiedź:** Wzór: F = C × 9 / 5 + 32.

### Zadanie 4 — Dwa liczniki — średnie

Stwórz `Licznik` z początkową wartością 0, metodą `dodaj(ile)` i `resetuj()`. Zwiększ pierwszy o 8, drugi o 3, wyzeruj pierwszy. Wypisz wartości przed resetem i po nim.

**Przykładowy wynik:**

```text
8 3
0 3
```

**Podpowiedź:** Stan musi należeć do instancji.

### Zadanie 5 — Plecak — popraw błędny program

Poniższy program powinien przechowywać osobną listę przedmiotów dla każdej instancji. Aktualnie drugi plecak również zawiera książkę. Popraw klasę i wyjaśnij przyczynę.

```python-run
class Plecak:
    przedmioty = []

a = Plecak()
b = Plecak()
a.przedmioty.append("książka")
print(a.przedmioty)
print(b.przedmioty)
```

**Przykładowy wynik:**

```text
['książka']
[]
```

**Podpowiedź:** Zastanów się, kiedy tworzona jest lista.

### Zadanie 6 — Zapas produktu — średnie

Utwórz `Magazyn` ze stanem początkowym 10 sztuk. Metoda `wydaj(ile)` odrzuca liczbę niedodatnią lub większą od stanu przez `ValueError`. Wydaj 3, spróbuj wydać 20 i 0, pokaż stan na końcu. Zakładamy całkowite argumenty.

**Przykładowy wynik:**

```text
Nieprawidłowa ilość.
Nieprawidłowa ilość.
7
```

**Podpowiedź:** Sprawdź wszystkie warunki przed odjęciem.

### Zadanie 7 — Koło i biblioteka math — średnie

Utwórz klasę `Kolo` z dodatnim promieniem. Niepoprawny promień ma wywołać `ValueError`. Metody `pole()` i `obwod()` mają korzystać z `math.pi`. Sprawdź promień 2, a następnie 0. Wyświetl wyniki do dwóch miejsc po przecinku. Zakładamy zwykłe skończone liczby.

**Przykładowy wynik:**

```text
12.57
12.57
Promień musi być dodatni.
```

**Podpowiedź:** Przypomnij sobie wzory i `import math` z lekcji 6.

### Zadanie 8 — Koszyk produktów — trudniejsze

Stwórz klasy `Produkt` (nazwa i cena w groszach) i `Koszyk` (osobna lista produktów). Koszyk ma udostępniać `dodaj()` oraz `suma()` zwracającą sumę w groszach. Dodaj zeszyt za 550 gr i długopis za 300 gr. Wyświetl wartość w złotych.

**Przykładowy wynik:**

```text
8.50 zł
```

**Podpowiedź:** Koszyk przechowuje obiekty, a nie same nazwy.

### Zadanie 9 — Dziennik ocen — trudniejsze

Zdefiniuj `Uczen` z imieniem i osobną listą ocen. Metoda `dodaj_ocene()` przyjmuje całkowite oceny 1–6 i zgłasza `ValueError` dla pozostałych. `srednia()` zwraca `None` przy braku ocen. Utwórz Olę (4, 6) i Jana (bez ocen), wypisz średnie, napisz testy błędnej oceny i niezależnych list.

**Przykładowy wynik:**

```text
5.0
None
```

**Podpowiedź:** Sprawdź zachowanie metody przed dodaniem oceny, po nim i po odrzuceniu błędu.

### Zadanie 10 — Rezerwacja miejsc — trudniejsze

Utwórz klasę `Sala` z liczbą 3 miejsc i listą numerów zajętych miejsc. `zarezerwuj(numer)` ma odrzucać numery spoza 1–3 i powtórną rezerwację przez `ValueError`. `wolne()` zwraca liczbę wolnych miejsc. Dla całkowitych numerów zarezerwuj 2, spróbuj jeszcze raz 2 i 4. Wyświetl liczbę wolnych miejsc.

**Przykładowy wynik:**

```text
Miejsce jest zajęte.
Nie istnieje takie miejsce.
2
```

**Podpowiedź:** Operator `in` sprawdza, czy numer jest już na liście.

### Zadanie dodatkowe — monety w skarbonce

Napisz klasę `Skarbonka` z kwotą początkową 0 groszy. Metody `wplac()` i `wyplac()` mają przyjmować dodatnią całkowitą kwotę w groszach. Nie pozwalaj wypłacić więcej niż zgromadzono. Metoda `__str__()` ma zwracać czytelne saldo. Zasil skarbonkę 1250 gr, wypłać 300 gr, spróbuj wypłacić 1000 gr i wpłacić 0. Dodaj testy.

**Przykładowy wynik:**

```text
Za mało środków.
Kwota musi być dodatnią liczbą groszy.
Saldo: 9,50 zł
```

**Podpowiedź:** Zwracaj opis z `__str__`, a wyjątki zgłaszaj przed zmianą salda.

## 16. Co wyświetli ten program?

Nie uruchamiaj przykładów od razu. Zapisz wynik na kartce, a następnie porównaj go z rzeczywistym zachowaniem kodu. W każdym przypadku fragment jest osobnym programem.

### Pytanie 1 — Dwie instancje

```python
class Punkt:
    def __init__(self, x):
        self.x = x

a = Punkt(2)
b = Punkt(5)
a.x += 3
print(a.x, b.x)
```

### Pytanie 2 — Przypisanie obiektu

```python
class Punkt:
    def __init__(self, x):
        self.x = x

a = Punkt(2)
b = a
b.x = 9
print(a.x)
```

### Pytanie 3 — Metoda zmienia stan

```python
class Licznik:
    def __init__(self):
        self.wartosc = 1

    def dodaj(self, ile):
        self.wartosc += ile

licznik = Licznik()
print(licznik.dodaj(3))
print(licznik.wartosc)
```

### Pytanie 4 — Atrybut klasy

```python
class Uczen:
    szkola = "A"

a = Uczen()
b = Uczen()
a.szkola = "B"
print(a.szkola, b.szkola, Uczen.szkola)
```

### Pytanie 5 — Lista ocen

```python
class Uczen:
    def __init__(self):
        self.oceny = []

a = Uczen()
b = Uczen()
a.oceny.append(6)
print(len(b.oceny))
```

### Pytanie 6 — Opis i metoda

```python
class Pudelko:
    def __init__(self):
        self.liczba = 2

    def __str__(self):
        return f"Liczba: {self.liczba}"

p = Pudelko()
p.liczba += 1
print(p)
```

---

## 17. Rozwiązania zadań — zajrzyj po samodzielnej próbie

Poniższe rozwiązania są przykładowe, nie jedyne poprawne. Porównaj reguły działania i wyniki, nie tylko nazwy zmiennych. Jeśli Twój kod rozwiązuje zadanie inaczej, sprawdź go na tych samych danych.

### Rozwiązanie 1 — Karta ucznia — podstawowe

```python-run
class Uczen:
    def __init__(self, imie, klasa_szkolna):
        self.imie = imie
        self.klasa_szkolna = klasa_szkolna

    def opis(self):
        return f"{self.imie} — {self.klasa_szkolna}"

ola = Uczen("Ola", "2A")
jan = Uczen("Jan", "3B")
print(ola.opis())
print(jan.opis())
```

**Przykładowy wynik:**

```text
Ola — 2A
Jan — 3B
```

**Wyjaśnienie:** `opis()` korzysta z danych aktualnego obiektu. Metoda zwraca tekst, a wywołujący go wyświetla.

### Rozwiązanie 2 — Prostokąt — podstawowe

```python-run
class Prostokat:
    def __init__(self, szerokosc, wysokosc):
        self.szerokosc = szerokosc
        self.wysokosc = wysokosc

    def pole(self):
        return self.szerokosc * self.wysokosc

    def obwod(self):
        return 2 * (self.szerokosc + self.wysokosc)

figura = Prostokat(4, 3)
print(figura.pole())
print(figura.obwod())
```

**Przykładowy wynik:**

```text
12
14
```

**Wyjaśnienie:** Metody nie potrzebują boków jako argumentów, ponieważ obiekt już je przechowuje. Na razie zakładamy dodatnie wymiary.

### Rozwiązanie 3 — Termometr — podstawowe

```python-run
class Termometr:
    def __init__(self, celsjusz):
        self.celsjusz = celsjusz

    def ustaw(self, celsjusz):
        self.celsjusz = celsjusz

    def fahrenheit(self):
        return self.celsjusz * 9 / 5 + 32

termometr = Termometr(0)
print(termometr.fahrenheit())
termometr.ustaw(100)
print(termometr.fahrenheit())
```

**Przykładowy wynik:**

```text
32.0
212.0
```

**Wyjaśnienie:** `ustaw()` zmienia dotychczasowy stan, a nie tworzy nowego termometru.

### Rozwiązanie 4 — Dwa liczniki — średnie

```python-run
class Licznik:
    def __init__(self):
        self.wartosc = 0

    def dodaj(self, ile):
        self.wartosc += ile

    def resetuj(self):
        self.wartosc = 0

a = Licznik()
b = Licznik()
a.dodaj(8)
b.dodaj(3)
print(a.wartosc, b.wartosc)
a.resetuj()
print(a.wartosc, b.wartosc)
```

**Przykładowy wynik:**

```text
8 3
0 3
```

**Wyjaśnienie:** Wyzerowanie `a` nie wpływa na `b`. Obie instancje mają odrębne atrybuty.

### Rozwiązanie 5 — Plecak — popraw błędny program

```python-run
class Plecak:
    def __init__(self):
        self.przedmioty = []

a = Plecak()
b = Plecak()
a.przedmioty.append("książka")
print(a.przedmioty)
print(b.przedmioty)
```

**Przykładowy wynik:**

```text
['książka']
[]
```

**Wyjaśnienie:** Lista zdefiniowana bezpośrednio w klasie byłaby współdzielona. `__init__` tworzy osobną listę dla każdego obiektu.

### Rozwiązanie 6 — Zapas produktu — średnie

```python-run
class Magazyn:
    def __init__(self):
        self.stan = 10

    def wydaj(self, ile):
        if ile <= 0 or ile > self.stan:
            raise ValueError("Nieprawidłowa ilość.")
        self.stan -= ile

magazyn = Magazyn()
magazyn.wydaj(3)
for ile in [20, 0]:
    try:
        magazyn.wydaj(ile)
    except ValueError as blad:
        print(blad)
print(magazyn.stan)
```

**Przykładowy wynik:**

```text
Nieprawidłowa ilość.
Nieprawidłowa ilość.
7
```

**Wyjaśnienie:** Pierwsza poprawna operacja zmniejsza stan do 7. Każda błędna kończy się wyjątkiem przed zmianą stanu.

### Rozwiązanie 7 — Koło i biblioteka math — średnie

```python-run
import math

class Kolo:
    def __init__(self, promien):
        if promien <= 0:
            raise ValueError("Promień musi być dodatni.")
        self.promien = promien

    def pole(self):
        return math.pi * self.promien ** 2

    def obwod(self):
        return 2 * math.pi * self.promien

kolo = Kolo(2)
print(f"{kolo.pole():.2f}")
print(f"{kolo.obwod():.2f}")
try:
    Kolo(0)
except ValueError as blad:
    print(blad)
```

**Przykładowy wynik:**

```text
12.57
12.57
Promień musi być dodatni.
```

**Wyjaśnienie:** Sprawdzenie w `__init__` odrzuca niedodatni promień przed zakończeniem tworzenia obiektu. Zaokrąglenie dotyczy wyświetlania.

### Rozwiązanie 8 — Koszyk produktów — trudniejsze

```python-run
class Produkt:
    def __init__(self, nazwa, cena_grosze):
        self.nazwa = nazwa
        self.cena_grosze = cena_grosze

class Koszyk:
    def __init__(self):
        self.produkty = []

    def dodaj(self, produkt):
        self.produkty.append(produkt)

    def suma(self):
        wynik = 0
        for produkt in self.produkty:
            wynik += produkt.cena_grosze
        return wynik

koszyk = Koszyk()
assert koszyk.suma() == 0
koszyk.dodaj(Produkt("Zeszyt", 550))
koszyk.dodaj(Produkt("Długopis", 300))
print(f"{koszyk.suma() / 100:.2f} zł")
```

**Przykładowy wynik:**

```text
8.50 zł
```

**Wyjaśnienie:** Koszyk jest przykładem kompozycji. Suma odczytuje ceny kolejnych obiektów, a pusta lista daje zero.

### Rozwiązanie 9 — Dziennik ocen — trudniejsze

```python-run
class Uczen:
    def __init__(self, imie):
        self.imie = imie
        self.oceny = []

    def dodaj_ocene(self, ocena):
        if type(ocena) is not int or not 1 <= ocena <= 6:
            raise ValueError("Nieprawidłowa ocena.")
        self.oceny.append(ocena)

    def srednia(self):
        if not self.oceny:
            return None
        return sum(self.oceny) / len(self.oceny)

ola = Uczen("Ola")
jan = Uczen("Jan")
ola.dodaj_ocene(4)
ola.dodaj_ocene(6)
assert ola.srednia() == 5
assert jan.srednia() is None
for zla in [0, 7, 2.5, "5", True]:
    try:
        ola.dodaj_ocene(zla)
    except ValueError:
        pass
    else:
        raise AssertionError("Zaakceptowano błędną ocenę.")
assert ola.oceny == [4, 6]
assert jan.oceny == []
print(ola.srednia())
print(jan.srednia())
```

**Przykładowy wynik:**

```text
5.0
None
```

**Wyjaśnienie:** Testy potwierdzają nie tylko wynik, ale też brak zmiany danych, gdy metoda odrzuca argument.

### Rozwiązanie 10 — Rezerwacja miejsc — trudniejsze

```python-run
class Sala:
    def __init__(self):
        self.liczba_miejsc = 3
        self.zajete = []

    def zarezerwuj(self, numer):
        if not 1 <= numer <= self.liczba_miejsc:
            raise ValueError("Nie istnieje takie miejsce.")
        if numer in self.zajete:
            raise ValueError("Miejsce jest zajęte.")
        self.zajete.append(numer)

    def wolne(self):
        return self.liczba_miejsc - len(self.zajete)

sala = Sala()
sala.zarezerwuj(2)
for numer in [2, 4]:
    try:
        sala.zarezerwuj(numer)
    except ValueError as blad:
        print(blad)
assert sala.zajete == [2]
print(sala.wolne())
```

**Przykładowy wynik:**

```text
Miejsce jest zajęte.
Nie istnieje takie miejsce.
2
```

**Wyjaśnienie:** Warunki chronią stan przed powtórzeniami i nieistniejącymi numerami. Jedno zajęte miejsce oznacza dwa wolne.

### Rozwiązanie 11 — Zadanie dodatkowe — monety w skarbonce

```python-run
class Skarbonka:
    def __init__(self):
        self.saldo = 0

    def sprawdz_kwote(self, kwota):
        if type(kwota) is not int or kwota <= 0:
            raise ValueError("Kwota musi być dodatnią liczbą groszy.")

    def wplac(self, kwota):
        self.sprawdz_kwote(kwota)
        self.saldo += kwota

    def wyplac(self, kwota):
        self.sprawdz_kwote(kwota)
        if kwota > self.saldo:
            raise ValueError("Za mało środków.")
        self.saldo -= kwota

    def __str__(self):
        zlote = self.saldo // 100
        grosze = self.saldo % 100
        return f"Saldo: {zlote},{grosze:02d} zł"

skarbonka = Skarbonka()
skarbonka.wplac(1250)
skarbonka.wyplac(300)
try:
    skarbonka.wyplac(1000)
except ValueError as blad:
    print(blad)
try:
    skarbonka.wplac(0)
except ValueError as blad:
    print(blad)
assert skarbonka.saldo == 950
assert Skarbonka().saldo == 0
print(skarbonka)
```

**Przykładowy wynik:**

```text
Za mało środków.
Kwota musi być dodatnią liczbą groszy.
Saldo: 9,50 zł
```

**Wyjaśnienie:** Wspólna metoda `sprawdz_kwote()` usuwa powtórzenie walidacji. `//` oraz `%` rozdzielają złote i grosze bez użycia liczb zmiennoprzecinkowych, a `02d` uzupełnia liczbę do dwóch cyfr.

## 18. Odpowiedzi — „Co wyświetli ten program?”

### Odpowiedź 1 — Dwie instancje

**Przykładowy wynik:**

```text
5 5
```

Obie wartości na końcu są równe, ale obiekty pozostają niezależne.

### Odpowiedź 2 — Przypisanie obiektu

**Przykładowy wynik:**

```text
9
```

Obie zmienne wskazują na ten sam obiekt.

### Odpowiedź 3 — Metoda zmienia stan

**Przykładowy wynik:**

```text
None
4
```

Metoda bez `return` zwraca `None`, ale zmienia atrybut.

### Odpowiedź 4 — Atrybut klasy

**Przykładowy wynik:**

```text
B A A
```

Atrybut instancji przesłania atrybut klasy tylko dla `a`.

### Odpowiedź 5 — Lista ocen

**Przykładowy wynik:**

```text
0
```

Lista `b` została utworzona oddzielnie w `__init__`.

### Odpowiedź 6 — Opis i metoda

**Przykładowy wynik:**

```text
Liczba: 3
```

`print(p)` korzysta z `__str__`, które odczytuje aktualny stan.

## 19. Słowniczek najważniejszych pojęć

| Pojęcie | Znaczenie |
|---|---|
| Programowanie obiektowe | Sposób organizacji kodu wokół obiektów, ich danych i zachowań. |
| Klasa (`class`) | Definicja rodzaju obiektu. |
| Instancja | Konkretny obiekt utworzony na podstawie klasy. |
| Atrybut | Wartość dostępna przez nazwę, np. `uczen.imie`. |
| Metoda | Funkcja związana z klasą; metoda instancji otrzymuje obiekt. |
| `self` | Umowna nazwa pierwszego parametru metody instancji. |
| `__init__` | Specjalna metoda inicjalizująca stan podczas tworzenia instancji. |
| Stan | Aktualne wartości atrybutów obiektu. |
| Atrybut klasy | Atrybut należący do klasy i dostępny także przez instancje, o ile nie jest przesłonięty. |
| Atrybut instancji | Atrybut konkretnego obiektu. |
| `is` | Sprawdza, czy dwie wartości wskazują na ten sam obiekt. |
| Kompozycja | Organizowanie obiektów tak, że jeden przechowuje lub wykorzystuje inne. |
| `__str__` | Specjalna metoda zwracająca czytelny tekstowy opis obiektu. |
| `assert` | Warunek sprawdzany w normalnym trybie Pythona, zgłaszający `AssertionError` w razie fałszu. |

## 20. Podsumowanie lekcji

Najważniejsze jest zrozumienie, że klasa jest definicją, a obiekt przechowuje konkretny stan. `self` umożliwia metodom pracę z tym właśnie obiektem. Nie musisz jeszcze znać całej teorii programowania obiektowego, aby tworzyć przydatne klasy.

Po tej lekcji powinieneś umieć odpowiedzieć na sześć pytań:

1. Dlaczego `Uczen("Ola")` i `Uczen("Jan")` to dwa różne obiekty?
2. Co robi `self.imie = imie` i czym różnią się obie strony przypisania?
3. Dlaczego metoda `dodaj_ocene()` nie potrzebuje imienia ucznia?
4. Dlaczego lista ocen powinna powstać w `__init__`?
5. Czy `a = b` kopiuje obiekt?
6. Jak sprawdzić, czy błędne wywołanie metody nie zmieniło stanu?

**Czy możesz przejść dalej?** Bez notatek napisz klasę `Lampka`, której początkowy stan to `False`. Dodaj metody `wlacz()` i `wylacz()` zmieniające stan. Utwórz dwie lampki, włącz pierwszą, następnie sprawdź przez `assert`, że druga pozostaje wyłączona. Wyjaśnij, do czego odnosi się `self` podczas każdego wywołania. Jeśli potrafisz to wykonać i wyjaśnić, rozumiesz kluczowy mechanizm tej lekcji.

## 21. Co dalej? — Python w praktyce — Poziom II — Lekcja 3 (13)

Proponowany temat następnej lekcji: **programowanie obiektowe — enkapsulacja, właściwości i odpowiedzialność klas**. Poznamy konwencję atrybutów wewnętrznych, `@property`, kontrolę dostępu do stanu i projektowanie metod. Dziedziczenie oraz polimorfizm zostawimy na kolejny etap, aby nie wprowadzać zbyt wielu nowych pojęć jednocześnie.

---

*Materiał szkoleniowy — Python w praktyce, Poziom II, Lekcja 2 (12). Gotowe przykłady, projekt i rozwiązania znajdują się w dołączonym archiwum ZIP.*

