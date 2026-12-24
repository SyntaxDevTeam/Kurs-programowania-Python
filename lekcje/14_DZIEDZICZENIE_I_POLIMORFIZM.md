# Python w praktyce — Poziom II — Lekcja 4 (14)

**Poziom:** średniozaawansowany — poziom II  
**Temat:** dziedziczenie i polimorfizm — wspólny kod i różne zachowania obiektów  
**Czas:** około 60–90 minut (teoria i podstawowe ćwiczenia); projekt i pozostałe zadania można dokończyć na drugim spotkaniu  
**Potrzebujesz:** Pythona 3 oraz edytora, np. Thonny lub Visual Studio Code.

> **Jak pracować z lekcją?** Najpierw przeczytaj opis przykładu. Spróbuj przewidzieć wynik, a potem uruchom kod oznaczony `python-run`. W części zadań i w pytaniach „Co wyświetli ten program?” znajdują się zwykłe bloki `python` — nie dostają przycisku uruchamiania w Twoim podglądzie. Rozwiązania znajdziesz dopiero po zadaniach. Projekt wieloplikowy uruchamiaj z dołączonej paczki ZIP, ponieważ pojedynczy plik wymaga pozostałych modułów.

## Czego nauczysz się w tej lekcji?

Po przepracowaniu materiału będziesz umieć:

- wyjaśnić, czym różnią się **klasa bazowa** i **klasa potomna**;
- odziedziczyć atrybuty oraz metody bez przepisywania istniejącego kodu;
- nadpisać metodę (*override*), by obiekt zachowywał się inaczej;
- poprawnie używać `super().__init__(...)` i `super().metoda()`;
- wyjaśnić **polimorfizm**, czyli wywoływanie tej samej operacji na różnych obiektach;
- korzystać z odziedziczonych właściwości `@property`;
- odróżniać dziedziczenie od **kompozycji**;
- zaplanować wspólną klasę `Pozycja` oraz klasy `Ksiazka` i `Czasopismo`;
- sprawdzać błędne operacje i pisać podstawowe testy obiektów.

---

## 1. Przypomnienie z lekcji 3 (13)

W poprzedniej lekcji poznaliśmy enkapsulację. Obiekt sam powinien pilnować, aby jego stan był poprawny. Zamiast pozwalać dowolnie zmieniać stan konta, przygotowaliśmy bezpieczne metody i właściwości.

```python-run
class Konto:
    def __init__(self, saldo):
        if saldo < 0:
            raise ValueError("Saldo nie może być ujemne.")
        self._saldo = saldo

    @property
    def saldo(self):
        return self._saldo

konto = Konto(100)
print(konto.saldo)
```

**Wynik:**

```text
100
```

Zwróć uwagę, że odczytujemy `konto.saldo` bez nawiasów. Właściwość `@property` sprawia, że dostęp wygląda jak do zwykłego atrybutu, choć może wykonywać kod. Obecnie jednak znamy tylko jeden rodzaj konta. Co zrobić, gdy chcemy dodać **konto oszczędnościowe**, które ma wszystkie podstawowe cechy konta, ale dodatkowo potrafi pokazać specjalny opis? Właśnie tu przydaje się dziedziczenie.

## 2. Po co w ogóle dziedziczenie?

Wyobraź sobie szkolną bibliotekę. Każda książka ma tytuł i identyfikator. Czasopismo także ma tytuł i identyfikator. Oba rodzaje pozycji można wypożyczyć i zwrócić. Książka ma jednak **autora**, a czasopismo — **numer wydania**.

Bez dziedziczenia moglibyśmy stworzyć dwie zupełnie osobne klasy i skopiować do nich takie same metody. Z czasem powstałby problem: gdy poprawimy błąd w wypożyczaniu książek, łatwo zapomnieć o identycznym błędzie w czasopismach.

**Dziedziczenie pozwala umieścić wspólne zachowania w jednej klasie i korzystać z nich w klasach bardziej szczegółowych.** Nie jest to obowiązek — czasem dwie osobne klasy lub kompozycja będą lepszym rozwiązaniem. Nauczymy się rozpoznawać te sytuacje.

| Pojęcie | Proste znaczenie | Przykład |
|---|---|---|
| Klasa bazowa (rodzic) | Ogólny wzór z cechami wspólnymi | `Pozycja` |
| Klasa potomna (dziecko) | Bardziej szczegółowy rodzaj obiektu | `Ksiazka` |
| Dziedziczenie | Korzystanie z cech klasy bazowej | `class Ksiazka(Pozycja)` |
| Nadpisanie metody | Nowa wersja odziedziczonej operacji | `Ksiazka.opis()` |
| Polimorfizm | To samo wywołanie, inne wykonanie | `pozycja.opis()` |

**Do zapamiętania:** klasa bazowa nie przechowuje listy wszystkich obiektów potomnych. Opisuje wspólne właściwości i zachowania.

## 3. Pierwsze dziedziczenie: `class Pies(Zwierze)`

Zaczniemy od dwóch małych klas, które nie wymagają dodatkowych bibliotek.

```python-run
class Zwierze:
    def __init__(self, imie):
        self.imie = imie

    def przedstaw_sie(self):
        return f"Mam na imię {self.imie}."


class Pies(Zwierze):
    def szczekaj(self):
        return "Hau!"


azor = Pies("Azor")
print(azor.przedstaw_sie())
print(azor.szczekaj())
```

**Wynik:**

```text
Mam na imię Azor.
Hau!
```

### Analiza linijka po linijce

1. `class Zwierze:` tworzy klasę bazową.
2. W jej `__init__` zapisujemy imię obiektu.
3. `przedstaw_sie()` jest zwykłą metodą tej klasy.
4. `class Pies(Zwierze):` oznacza: nowa klasa `Pies` **dziedziczy** po `Zwierze`.
5. `Pies` dodaje własną metodę `szczekaj()`.
6. `azor = Pies("Azor")` tworzy obiekt psa. Klasa `Pies` nie ma własnej metody `__init__`, więc korzysta z odziedziczonej metody inicjalizującej.
7. `azor.przedstaw_sie()` działa mimo że metoda została zdefiniowana w `Zwierze`.
8. `azor.szczekaj()` działa, bo została zdefiniowana w `Pies`.

**Spróbuj:** dodaj metodę `odpocznij()` do `Zwierze`. Czy nowy pies będzie mógł jej używać? Tak — ponieważ dziedziczy także tę metodę.

## 4. Jak Python szuka metody?

Gdy piszesz `azor.przedstaw_sie()`, Python poszukuje odpowiedniej metody dla obiektu `azor`. Jeżeli nie znajduje jej w klasie `Pies`, sprawdza klasę bazową `Zwierze`. Dzięki temu nie trzeba ponownie pisać metody.

To uproszczony opis dla **pojedynczego dziedziczenia**, z którym pracujemy w tej lekcji. Python ma bardziej ogólny mechanizm ustalania kolejności szukania metod (MRO), przydatny zwłaszcza przy dziedziczeniu z wielu klas. Nie musisz teraz poznawać jego szczegółów.

Pomyśl o dziedziczeniu jak o pytaniu: „Czy klasa `Pies` ma swoją metodę? Jeśli nie, czy odziedziczyła ją z `Zwierze`?”.

## 5. Nadpisywanie metod — co oznacza *override*?

Czasem chcemy, aby obiekt potomny wykonał daną czynność **inaczej** niż obiekt klasy bazowej. Pisząc metodę w klasie potomnej pod tą samą nazwą, nadpisujemy zachowanie odziedziczone.

```python-run
class Zwierze:
    def daj_glos(self):
        return "Zwierzę wydaje dźwięk."


class Kot(Zwierze):
    def daj_glos(self):
        return "Miau!"


zwierze = Zwierze()
kot = Kot()
print(zwierze.daj_glos())
print(kot.daj_glos())
```

**Wynik:**

```text
Zwierzę wydaje dźwięk.
Miau!
```

`Kot` nie usuwa metody z `Zwierze` i nie zmienia zachowania każdego zwierzęcia. Definiuje **własną wersję** metody `daj_glos()`.

- `zwierze.daj_glos()` używa wersji z `Zwierze`.
- `kot.daj_glos()` używa wersji z `Kot`.

Nazwa metody i sposób jej wywołania pozostają takie same. Różni się działanie. W tym mechanizmie kryje się ważny element polimorfizmu, do którego zaraz przejdziemy.

## 6. `super()` — jak odwołać się do klasy bazowej?

`super()` pozwala skorzystać z implementacji zgodnej z kolejnością dziedziczenia, którą dla naszego prostego przykładu jest metoda z klasy bazowej. Szczególnie przydatne są dwa przypadki.

### 6.1. `super().__init__()` — wspólna inicjalizacja

Załóżmy, że każda osoba ma imię, ale uczeń dodatkowo ma nazwę klasy szkolnej. Nie chcemy przepisywać zapisywania imienia.

```python-run
class Osoba:
    def __init__(self, imie):
        self.imie = imie


class Uczen(Osoba):
    def __init__(self, imie, klasa):
        super().__init__(imie)
        self.klasa = klasa


ola = Uczen("Ola", "2A")
print(ola.imie)
print(ola.klasa)
```

**Wynik:**

```text
Ola
2A
```

Gdy tworzymy `Uczen("Ola", "2A")`, dzieje się kolejno:

1. Python uruchamia `Uczen.__init__` z argumentami `"Ola"`, `"2A"`.
2. `super().__init__(imie)` wykonuje inicjalizację odziedziczoną z `Osoba`.
3. W `Osoba.__init__` zostaje zapisane `self.imie = "Ola"`.
4. Po powrocie do `Uczen.__init__` zapisujemy `self.klasa = "2A"`.
5. Nowy obiekt ma **oba atrybuty**.

**Typowy błąd:** jeśli napiszesz własne `Uczen.__init__`, ale zapomnisz o `super().__init__(imie)`, obiekt może nie dostać atrybutu `imie`. Samo dziedziczenie nie uruchamia automatycznie inicjalizatora rodzica, gdy potomek definiuje własny `__init__`.

### 6.2. `super().opis()` — rozszerzanie zachowania

```python-run
class Produkt:
    def opis(self):
        return "Produkt sklepowy"


class Ksiazka(Produkt):
    def opis(self):
        return super().opis() + " — książka"


print(Ksiazka().opis())
```

**Wynik:**

```text
Produkt sklepowy — książka
```

Klasa `Ksiazka` nie tworzy całego opisu od początku. Bierze część przygotowaną przez rodzica i **dokleja** dodatkową informację. To właśnie różnica między nadpisaniem metody a rozszerzeniem jej działania przez `super()`.

## 7. Polimorfizm — jedna operacja, różne odpowiedzi

Słowo *polimorfizm* brzmi skomplikowanie, ale oznacza coś praktycznego: **ten sam kod może wywoływać tę samą operację na różnych obiektach, a każdy obiekt odpowiada zgodnie ze swoim rodzajem**.

```python-run
class Kot:
    def glos(self):
        return "Miau!"


class Pies:
    def glos(self):
        return "Hau!"


zwierzeta = [Kot(), Pies(), Kot()]
for zwierze in zwierzeta:
    print(zwierze.glos())
```

**Wynik:**

```text
Miau!
Hau!
Miau!
```

### Dlaczego to działa?

Pętla `for` wykonuje za każdym razem tę samą instrukcję: `zwierze.glos()`. Nie sprawdza, czy obiekt jest kotem czy psem. Każdy obiekt ma metodę `glos()`, więc sam wie, co zrobić.

Co ciekawe, w tym konkretnym przykładzie **`Kot` i `Pies` nie dziedziczą po wspólnej klasie**. W Pythonie samo posiadanie odpowiedniej metody często wystarcza, by używać obiektów w ten sam sposób. Czasem nazywa się to *duck typing*.

Dziedziczenie i polimorfizm **nie są tym samym**: dziedziczenie pomaga współdzielić kod i organizować rodzaje obiektów, a polimorfizm pomaga obsługiwać różne obiekty przez wspólny sposób wywołania.

## 8. Polimorfizm ze wspólną klasą bazową

Możemy również z góry określić, jaką metodę powinny posiadać klasy potomne.

```python-run
class Powiadomienie:
    def wyslij(self):
        raise NotImplementedError("Podklasa musi określić sposób wysyłki")


class Email(Powiadomienie):
    def wyslij(self):
        return "Wysłano e-mail."


class SMS(Powiadomienie):
    def wyslij(self):
        return "Wysłano SMS."


powiadomienia = [Email(), SMS()]
for powiadomienie in powiadomienia:
    print(powiadomienie.wyslij())
```

**Wynik:**

```text
Wysłano e-mail.
Wysłano SMS.
```

Klasa bazowa `Powiadomienie` zawiera metodę `wyslij()` zgłaszającą `NotImplementedError`. To sygnał dla programisty: „konkretne powiadomienie powinno mieć własny sposób wysyłania”. `Email` oraz `SMS` nadpisują tę metodę.

**Ważne doprecyzowanie:** sama metoda z `raise NotImplementedError` **nie czyni klasy formalnie abstrakcyjną**. Python nadal pozwala utworzyć `Powiadomienie()`, a błąd pojawi się dopiero przy wywołaniu `wyslij()`. Formalne klasy abstrakcyjne poznamy później.

### Kiedy może się to przydać?

Wyobraź sobie aplikację wysyłającą wiadomości. Pętla nie musi posiadać osobnego `if` dla e-maila i SMS-a. Wystarczy, że każdy obiekt umie wykonać `wyslij()`. Dodanie kolejnego rodzaju powiadomienia nie wymaga zmiany tej pętli.

## 9. Czy odziedziczymy też `@property`?

Tak. Metody i właściwości klasy bazowej mogą być używane przez klasy potomne. To szczególnie przydatne po lekcji 13, w której uczyliśmy się chronić stan obiektu.

```python-run
class Konto:
    def __init__(self, saldo):
        if saldo < 0:
            raise ValueError("Saldo nie może być ujemne.")
        self._saldo = saldo

    @property
    def saldo(self):
        return self._saldo


class KontoOszczednosciowe(Konto):
    def opis(self):
        return f"Oszczędności: {self.saldo} zł"


konto = KontoOszczednosciowe(120)
print(konto.opis())
```

**Wynik:**

```text
Oszczędności: 120 zł
```

`KontoOszczednosciowe` korzysta z odziedziczonego `__init__` oraz właściwości `saldo`. Nie musi tworzyć ich ponownie. Nowa metoda `opis()` odczytuje je tak samo jak użytkownik klasy: przez `self.saldo`.

**Uwaga:** znak podkreślenia w `_saldo` nadal oznacza wewnętrzny atrybut według konwencji. Dziedziczenie nie zmienia tego, że programista powinien korzystać z publicznych metod i właściwości.

## 10. Dziedziczenie a kompozycja — dwie różne relacje

Nie każda klasa musi dziedziczyć po innej. Pomocne są dwa pytania:

- **Czy A jest rodzajem B?** Pies jest rodzajem zwierzęcia; książka jest rodzajem pozycji bibliotecznej. Rozważ dziedziczenie.
- **Czy A ma B lub używa B?** Samochód ma silnik, biblioteka przechowuje książki. Rozważ kompozycję.

Przykład kompozycji:

```python-run
class Silnik:
    def uruchom(self):
        return "Silnik pracuje."


class Samochod:
    def __init__(self):
        self.silnik = Silnik()

    def jedz(self):
        return self.silnik.uruchom() + " Samochód jedzie."


print(Samochod().jedz())
```

**Wynik:**

```text
Silnik pracuje. Samochód jedzie.
```

`Samochod` nie dziedziczy po `Silnik`. Przechowuje go w atrybucie `self.silnik`, a następnie wywołuje jego metodę. Właśnie tak działa **kompozycja**: obiekt wykorzystuje drugi obiekt do wykonania zadania.

| Sytuacja | Rozsądny wybór | Dlaczego? |
|---|---|---|
| `Pies` i `Zwierze` | Dziedziczenie | Pies jest zwierzęciem. |
| `Ksiazka` i `Pozycja` | Dziedziczenie | Książka jest pozycją biblioteczną. |
| `Samochod` i `Silnik` | Kompozycja | Samochód ma silnik, ale nie jest silnikiem. |
| `Biblioteka` i `Ksiazka` | Kompozycja | Biblioteka przechowuje książki, a nie jest książką. |

To podpowiedzi, a nie nieomylne prawa. Dziedziczenie jest użyteczne wtedy, gdy potomka można sensownie użyć tam, gdzie oczekujemy obiektu bazowego, i gdy nie łamie to obietnic jego metod. Nie buduj drzewa klas tylko po to, by zaoszczędzić kilka linijek.

## 11. `isinstance()` — sprawdzanie rodzaju obiektu

Czasem trzeba odrzucić obiekt, który nie pasuje do określonego miejsca. Python udostępnia funkcję `isinstance(obiekt, Klasa)`:

```python-run
class Zwierze:
    pass

class Pies(Zwierze):
    pass

azor = Pies()
print(isinstance(azor, Pies))
print(isinstance(azor, Zwierze))
print(isinstance("Azor", Zwierze))
```

**Wynik:**

```text
True
True
False
```

Pies jest jednocześnie instancją `Pies` oraz `Zwierze` z punktu widzenia `isinstance()`. Przyda nam się to w bibliotece do sprawdzania, czy dodawany obiekt jest pozycją biblioteczną.

**Nie nadużywaj `isinstance()`.** Jeśli jedyne, czego potrzebujesz, to wywołanie `opis()`, nie musisz za każdym razem sprawdzać typu. Często właśnie polimorfizm pozwala pozbyć się zbędnych rozgałęzień.

## 12. Projekt główny — biblioteka szkolna z różnymi typami pozycji

Rozbudujemy projekt z poprzednich lekcji. Obecnie biblioteka ma już klasy i kontrolowane operacje. Teraz powinna obsługiwać również czasopisma — bez kopiowania całego kodu wypożyczania.

### Wymagania projektu

1. `Pozycja` przechowuje identyfikator, tytuł i informację o wypożyczeniu.
2. `Ksiazka(Pozycja)` dodaje autora.
3. `Czasopismo(Pozycja)` dodaje numer wydania.
4. Oba rodzaje obiektów mają własne `opis()`, ale korzystają ze wspólnej logiki wypożyczenia i zwrotu.
5. `Biblioteka` przechowuje pozycje i odrzuca powtarzające się identyfikatory.
6. Menu pozwala wyświetlić katalog, wypożyczyć oraz zwrócić pozycję.
7. Błędna operacja nie zmienia poprawnego stanu obiektu.

### Struktura katalogu

```plaintext
projekt_biblioteka/
├── pozycja.py
├── ksiazka.py
├── czasopismo.py
├── biblioteka.py
├── main.py
└── testy.py
```

**Uruchamianie:** wszystkie sześć plików powinno znajdować się w jednym folderze. W terminalu przejdź do `projekt_biblioteka/`, wykonaj `python testy.py`, a następnie `python main.py`. W niektórych systemach polecenie uruchamiające Python 3 ma postać `python3`.

## 13. Projekt — `pozycja.py` (wspólne zasady)

```python-run
class Pozycja:
    """Podstawowe informacje i wypożyczanie pozycji bibliotecznej."""

    def __init__(self, identyfikator, tytul):
        if not isinstance(identyfikator, str) or not identyfikator.strip():
            raise ValueError("Identyfikator musi być niepustym tekstem.")
        if not isinstance(tytul, str) or not tytul.strip():
            raise ValueError("Tytuł musi być niepustym tekstem.")
        self._identyfikator = identyfikator.strip()
        self._tytul = tytul.strip()
        self._wypozyczona = False

    @property
    def identyfikator(self):
        return self._identyfikator

    @property
    def tytul(self):
        return self._tytul

    @property
    def dostepna(self):
        return not self._wypozyczona

    def wypozycz(self):
        if self._wypozyczona:
            raise ValueError("Pozycja jest już wypożyczona.")
        self._wypozyczona = True

    def zwroc(self):
        if not self._wypozyczona:
            raise ValueError("Pozycja jest już dostępna.")
        self._wypozyczona = False

    def opis(self):
        status = "dostępna" if self.dostepna else "wypożyczona"
        return f"{self.identyfikator}: {self.tytul} ({status})"
```

### Co jest tu najważniejsze?

- `__init__` zapisuje tylko poprawne identyfikatory i tytuły.
- `_wypozyczona` jest wewnętrznym stanem obiektu.
- `dostepna` udostępnia go bez pozwalania na swobodne przypisywanie do właściwości.
- `wypozycz()` i `zwroc()` kontrolują reguły działania.
- `opis()` przygotowuje wspólną część opisu, która może być rozszerzana przez potomków.

**Dlaczego ustawiamy `_wypozyczona` na `True` dopiero po sprawdzeniu warunku?** Bo w razie błędu wcześniejszy stan obiektu ma pozostać nienaruszony. To zasada z lekcji 13.

## 14. Projekt — `ksiazka.py` i `czasopismo.py`

### `ksiazka.py`

```python-run
from pozycja import Pozycja


class Ksiazka(Pozycja):
    def __init__(self, identyfikator, tytul, autor):
        super().__init__(identyfikator, tytul)
        if not isinstance(autor, str) or not autor.strip():
            raise ValueError("Autor musi być niepustym tekstem.")
        self._autor = autor.strip()

    @property
    def autor(self):
        return self._autor

    def opis(self):
        return "Książka — " + super().opis() + f"; autor: {self.autor}"
```

### `czasopismo.py`

```python-run
from pozycja import Pozycja


class Czasopismo(Pozycja):
    def __init__(self, identyfikator, tytul, numer):
        super().__init__(identyfikator, tytul)
        if type(numer) is not int or numer < 1:
            raise ValueError("Numer czasopisma musi być dodatnią liczbą całkowitą.")
        self._numer = numer

    @property
    def numer(self):
        return self._numer

    def opis(self):
        return "Czasopismo — " + super().opis() + f"; numer: {self.numer}"
```

Oba pliki zawierają wyraźne `super().__init__(...)`: wspólny identyfikator i tytuł ustawia `Pozycja`. Dodatkowe pola są sprawdzane osobno w klasie potomnej.

Zwróć uwagę na `opis()`: obie klasy rozszerzają tekst z `super().opis()`. Dzięki temu informacja o dostępności jest spójna niezależnie od rodzaju pozycji.

W `Czasopismo` zastosowaliśmy `type(numer) is int`, aby w tym prostym modelu numer był rzeczywiście liczbą całkowitą, a nie np. wartością `True` (w Pythonie `bool` jest podtypem `int`).

## 15. Projekt — `biblioteka.py` (kompozycja i polimorfizm)

```python-run
from pozycja import Pozycja


class Biblioteka:
    def __init__(self):
        self._pozycje = {}

    def dodaj(self, pozycja):
        if not isinstance(pozycja, Pozycja):
            raise TypeError("Do biblioteki można dodać tylko pozycję biblioteczną.")
        if pozycja.identyfikator in self._pozycje:
            raise ValueError("Ten identyfikator jest już zajęty.")
        self._pozycje[pozycja.identyfikator] = pozycja

    def znajdz(self, identyfikator):
        if identyfikator not in self._pozycje:
            raise ValueError("Nie ma pozycji o takim identyfikatorze.")
        return self._pozycje[identyfikator]

    def wypozycz(self, identyfikator):
        self.znajdz(identyfikator).wypozycz()

    def zwroc(self, identyfikator):
        self.znajdz(identyfikator).zwroc()

    def katalog(self):
        return [pozycja.opis() for pozycja in self._pozycje.values()]
```

`Biblioteka` **nie dziedziczy** po `Pozycja`. Przechowuje takie obiekty w słowniku. To kompozycja.

Warto dokładnie przeanalizować metodę `katalog()`:

```python-run
# Samodzielny przykład pokazujący istotę polimorfizmu.
class A:
    def opis(self):
        return "Opis obiektu A"

class B:
    def opis(self):
        return "Opis obiektu B"

obiekty = [A(), B()]
opisy = [obiekt.opis() for obiekt in obiekty]
print(opisy)
```

**Wynik:**

```text
['Opis obiektu A', 'Opis obiektu B']
```

Zapis w nawiasach kwadratowych to skrócona forma budowania listy (*list comprehension*). Jeżeli jeszcze nie znasz tej formy, odpowiada ona poniższemu kodowi:

```python-run
opisy = []
for obiekt in ["Książka", "Czasopismo"]:
    opisy.append(obiekt)
print(opisy)
```

W naszym projekcie każda pozycja ma `opis()`. Python sam wybiera właściwą wersję metody — nie musimy pisać `if isinstance(pozycja, Ksiazka)` przy wyświetlaniu każdej linii katalogu.

## 16. Projekt — `main.py` i `testy.py`

### `main.py`: menu dla użytkownika

```python-run
from biblioteka import Biblioteka
from ksiazka import Ksiazka
from czasopismo import Czasopismo


def uruchom():
    biblioteka = Biblioteka()
    biblioteka.dodaj(Ksiazka("K1", "Lalka", "Bolesław Prus"))
    biblioteka.dodaj(Czasopismo("C1", "Świat Nauki", 7))

    while True:
        print("\n=== BIBLIOTEKA ===")
        print("1. Pokaż katalog")
        print("2. Wypożycz pozycję")
        print("3. Zwróć pozycję")
        print("4. Zakończ")
        wybor = input("Wybór: ").strip()

        try:
            if wybor == "1":
                for opis in biblioteka.katalog():
                    print(opis)
            elif wybor == "2":
                numer = input("Podaj identyfikator: ").strip()
                biblioteka.wypozycz(numer)
                print("Wypożyczono.")
            elif wybor == "3":
                numer = input("Podaj identyfikator: ").strip()
                biblioteka.zwroc(numer)
                print("Zwrócono.")
            elif wybor == "4":
                print("Do zobaczenia!")
                break
            else:
                print("Wybierz numer od 1 do 4.")
        except ValueError as blad:
            print(f"Błąd: {blad}")


if __name__ == "__main__":
    uruchom()
```

Menu jest tylko warstwą kontaktu z użytkownikiem. Nie kontroluje samodzielnie reguł wypożyczeń — robią to obiekty `Pozycja`. Komunikaty błędów obsługujemy przez `try` oraz `except ValueError`.

### `testy.py`: automatyczne sprawdzanie działania

```python-run
from biblioteka import Biblioteka
from ksiazka import Ksiazka
from czasopismo import Czasopismo
from pozycja import Pozycja


def oczekuj_bledu(rodzaj_bledu, funkcja):
    try:
        funkcja()
    except rodzaj_bledu:
        return
    raise AssertionError(f"Oczekiwano wyjątku {rodzaj_bledu.__name__}.")


def testuj():
    b = Biblioteka()
    ksiazka = Ksiazka("K1", "Lalka", "Bolesław Prus")
    czasopismo = Czasopismo("C1", "Świat Nauki", 7)
    assert isinstance(ksiazka, Pozycja)
    assert isinstance(czasopismo, Pozycja)
    b.dodaj(ksiazka)
    b.dodaj(czasopismo)
    assert len(b.katalog()) == 2
    assert "autor: Bolesław Prus" in b.katalog()[0]
    assert "numer: 7" in b.katalog()[1]
    b.wypozycz("K1")
    assert not ksiazka.dostepna
    oczekuj_bledu(ValueError, lambda: b.wypozycz("K1"))
    assert not ksiazka.dostepna
    b.zwroc("K1")
    assert ksiazka.dostepna
    oczekuj_bledu(ValueError, lambda: b.zwroc("K1"))
    oczekuj_bledu(ValueError, lambda: b.dodaj(Ksiazka("K1", "Inna", "Autor")))
    assert len(b.katalog()) == 2
    oczekuj_bledu(ValueError, lambda: b.znajdz("NIE_MA"))
    oczekuj_bledu(TypeError, lambda: b.dodaj("napis"))
    oczekuj_bledu(ValueError, lambda: Czasopismo("C2", "Magazyn", 0))
    oczekuj_bledu(ValueError, lambda: Ksiazka(" ", "Tytuł", "Autor"))
    print("Wszystkie testy projektu zakończone poprawnie.")


if __name__ == "__main__":
    testuj()
```

Testy sprawdzają m.in. brak powtórnej rezerwacji tego samego egzemplarza, odrzucanie niepoprawnych danych, prawidłowy zwrot oraz fakt, że błędna operacja nie zmienia stanu. Funkcja `oczekuj_bledu()` to mały pomocnik używany w testach; nie musisz jeszcze znać rozbudowanych frameworków testowych.

**Przykładowy wynik uruchomienia `python testy.py`:**

```text
Wszystkie testy projektu zakończone poprawnie.
```

### Dodatkowe doświadczenie

Spróbuj w `main.py` dodać kolejne czasopismo z nowym identyfikatorem. Zauważ, że nie musisz niczego zmieniać w metodzie `Biblioteka.katalog()`. Oto korzyść z polimorfizmu w praktyce.

## 17. Typowe błędy początkujących

### Błąd A — zapomniany `super().__init__()`

```python
class Osoba:
    def __init__(self, imie):
        self.imie = imie

class Uczen(Osoba):
    def __init__(self, imie, klasa):
        self.klasa = klasa

print(Uczen("Ola", "2A").imie)
```

Wystąpi `AttributeError`, ponieważ własny `Uczen.__init__()` nie uruchomił inicjalizatora rodzica. **Poprawka:** dodaj `super().__init__(imie)` przed nadaniem `self.klasa`.

### Błąd B — niewłaściwa sygnatura nadpisanej metody

Gdy klasa bazowa przewiduje `wyslij(self, tresc)`, potomna metoda `wyslij(self)` bez argumentu może nie pasować do kodu oczekującego `wyslij("Witaj")`. Nadpisanie metody powinno zachowywać uzgodniony sposób jej wywołania.

### Błąd C — dziedziczenie tylko dlatego, że klasy są powiązane

`class Biblioteka(Ksiazka)` sugeruje, że biblioteka **jest książką**. To błędna relacja. Lepiej, żeby obiekt `Biblioteka` przechowywał obiekty `Ksiazka`.

### Błąd D — wywołanie metody z rodzica zamiast obiektu

W naszym projekcie do wyświetlenia opisu wystarcza `pozycja.opis()`. Zapis `Pozycja.opis(pozycja)` na sztywno wybiera implementację z rodzica i omija ewentualną wersję potomną.

### Błąd E — zmiana stanu przed sprawdzeniem reguły

Jeżeli metoda najpierw zapisze „wypożyczona”, a dopiero później odkryje błąd, obiekt może pozostać w niepoprawnym stanie. Najpierw walidacja, później zmiana.

### Błąd F — mieszanie kilku obowiązków

Klasa `Pozycja` nie musi pytać użytkownika o dane przez `input()` ani drukować całego menu. Takie obowiązki pozostawiamy `main.py`. Ułatwia to testowanie metod bez udziału człowieka.

### Błąd G — mylenie `NotImplementedError` z automatyczną abstrakcją

Zdefiniowanie metody, która zgłasza ten wyjątek, nie uniemożliwia utworzenia obiektu klasy bazowej. To świadomie zaplanowany wyjątek w razie wywołania metody bez implementacji.

## 18. Zadania do samodzielnego wykonania

**Zasady:** napisz każdy program samodzielnie w osobnym pliku `.py`. Najpierw przewiduj wyniki, a dopiero później uruchamiaj swoje rozwiązanie. W poleceniach nie ma gotowych rozwiązań ani uruchamialnych bloków. Korzystaj wyłącznie z narzędzi poznanych w lekcjach 1–14.

### Zadanie 1 — Zwierzęta i głosy (łatwe)

Napisz klasę `Zwierze` z metodą `glos()` zwracającą `Dźwięk zwierzęcia`. Dodaj klasy `Pies` i `Kot`, które dziedziczą po `Zwierze` i nadpisują metodę odpowiednio jako `Hau!` i `Miau!`. Umieść obiekty w liście w kolejności pies, kot, ogólne zwierzę. Wypisz głos każdego obiektu jedną pętlą.

**Oczekiwany wynik:**

```text
Hau!
Miau!
Dźwięk zwierzęcia
```

### Zadanie 2 — Uczeń dziedziczy po osobie (łatwe)

Zdefiniuj `Osoba` z imieniem i metodą `opis()` zwracającą np. `Osoba: Ola`. Utwórz `Uczen(Osoba)`, który dodatkowo przyjmuje nazwę klasy szkolnej, np. `2A`, i rozszerza opis przez `super().opis()`. Przy tworzeniu obiektu wykorzystaj `super().__init__()`. Wyświetl opis Oli.

**Oczekiwany wynik:** `Osoba: Ola, klasa: 2A`.

### Zadanie 3 — Rower (łatwe)

Klasa `Pojazd` ma zapisywać markę. Klasa `Rower(Pojazd)` dodaje dodatnią całkowitą liczbę biegów i metodę `opis()`. Odrzuć zero biegów przez `ValueError`. Utwórz rower marki `Romet` z 7 biegami.

**Oczekiwany wynik:** `Rower Romet: 7 biegów`.

### Zadanie 4 — Pola figur (średnie)

Przygotuj klasę `Figura` z metodą `pole()` zgłaszającą `NotImplementedError`. Dodaj `Kwadrat` (jeden bok) i `Prostokat` (dwa boki). Boki muszą być dodatnie. Włóż obiekty `Kwadrat(4)` i `Prostokat(3, 5)` do listy i wypisz ich pola wspólną pętlą.

**Oczekiwany wynik:**

```text
16
15
```

### Zadanie 5 — Dwa sposoby wysyłania wiadomości (średnie)

Zdefiniuj klasę `Powiadomienie` z metodą `wyslij()` zgłaszającą `NotImplementedError`. Klasy `Email` i `SMS` mają zwracać odpowiednio `E-mail wysłany` oraz `SMS wysłany`. Użyj jednej pętli do obsługi obu typów.

### Zadanie 6 — Produkt w promocji (średnie)

`Produkt` przyjmuje nazwę i cenę w złotych, a `cena_koncowa()` zwraca podaną cenę. `ProduktPromocyjny` dziedziczy po `Produkt`, dodaje rabat procentowy od 0 do 100 i nadpisuje `cena_koncowa()`. Użyj `super().cena_koncowa()`. Odrzuć ujemną cenę i rabat poza zakresem przez `ValueError`. Policz zwykły zeszyt za 10 zł i plecak za 100 zł z rabatem 20%. Wypisz ceny do dwóch miejsc po przecinku.

**Oczekiwany wynik:**

```text
10.00 zł
80.00 zł
```

### Zadanie 7 — Lampka (średnie)

`Urzadzenie` ma początkowy stan `False`, właściwość `wlaczone` do odczytu i metody `wlacz()` oraz `wylacz()`. `Lampka` dziedziczy te zachowania i dodaje `opis()`. Sprawdź opis przed włączeniem i po włączeniu.

**Oczekiwany wynik:**

```text
Lampka nie świeci
Lampka świeci
```

### Zadanie 8 — Postacie w grze (trudniejsze)

`Postac` ma metodę `akcja()`, która zgłasza `NotImplementedError`. `Gracz` zwraca `Gracz zbiera monety`, a `Potwor` — `Potwór patroluje teren`. Utwórz listę `[Gracz(), Potwor(), Gracz()]`, a następnie wywołaj metodę dla każdej postaci w pętli. Nie stosuj `if` do sprawdzania typu.

### Zadanie 9 — Bilet ulgowy (trudniejsze)

Klasa `Bilet` zapisuje nieujemną cenę i udostępnia `cena_koncowa()`. `BiletUlgowy` nadpisuje metodę, aby zwracać połowę ceny (ulga 50%). Utwórz oba rodzaje biletów o cenie początkowej 100 zł. Wyświetl wyniki z dokładnością do dwóch miejsc po przecinku.

**Oczekiwany wynik:**

```text
100.00 zł
50.00 zł
```

### Zadanie 10 — Rejestr szkolnych kart (trudniejsze)

Przygotuj klasę `Karta` (numer i imię). Dodaj `KartaUcznia` oraz `KartaNauczyciela`, które nadpisują `opis()` przez użycie `super().opis()`. Klasa `Rejestr` powinna przechowywać karty w słowniku, odrzucać niebędące kartami obiekty przez `TypeError`, a powtórny numer przez `ValueError`. Dodaj kartę Oli (`U1`) i Jana (`N1`), wyświetl oba opisy, a następnie spróbuj ponownie dodać kartę `U1`.

**Oczekiwany wynik:**

```text
Uczeń — U1: Ola
Nauczyciel — N1: Jan
Numer jest już zajęty.
```

### Zadanie dodatkowe — Środki transportu

Klasa `Transport` ma stawkę w złotych za kilometr (nieujemną). Metoda `oplata(km)` sprawdza, czy odległość jest nieujemna, i zwraca `stawka * km`. `Autobus` dziedziczy to obliczenie bez zmian. `Taksowka` rozszerza je o opłatę początkową 5 zł za pomocą `super().oplata(km)`. Dla 4 km oblicz koszt autobusu ze stawką 2 zł/km i taksówki ze stawką 3 zł/km.

**Oczekiwany wynik:**

```text
8.00 zł
17.00 zł
```

## 19. Co wyświetli ten program?

**Nie uruchamiaj przykładów przed zapisaniem odpowiedzi.** W tej sekcji specjalnie używamy `python`, a nie `python-run`.

### Pytanie 1 — Metoda odziedziczona

```python
class A:
    def tekst(self):
        return "A"

class B(A):
    pass

print(B().tekst())
```

### Pytanie 2 — Nadpisanie metody

```python
class A:
    def tekst(self):
        return "A"

class B(A):
    def tekst(self):
        return "B"

print(B().tekst())
```

### Pytanie 3 — `super()` rozszerza opis

```python
class A:
    def opis(self):
        return "A"

class B(A):
    def opis(self):
        return super().opis() + "B"

print(B().opis())
```

### Pytanie 4 — Inicjalizacja

```python
class Z:
    def __init__(self):
        self.liczba = 2

class D(Z):
    def __init__(self):
        super().__init__()
        self.liczba += 3

print(D().liczba)
```

### Pytanie 5 — Polimorfizm bez wspólnego rodzica

```python
class A:
    def nazwa(self):
        return "a"

class B:
    def nazwa(self):
        return "b"

for obiekt in [A(), B()]:
    print(obiekt.nazwa())
```

### Pytanie 6 — Dziedziczenie właściwości

```python
class Konto:
    def __init__(self, saldo):
        self._saldo = saldo

    @property
    def saldo(self):
        return self._saldo

class Premium(Konto):
    pass

print(Premium(15).saldo)
```

## 20. Rozwiązania zadań — zajrzyj dopiero po własnej próbie

Poniższy kod jest gotowy do uruchomienia. W przeciwieństwie do pytań i poleceń stosujemy tu `python-run`, bo na tym etapie możesz już porównać swoje rozwiązanie z przykładowym.

### Rozwiązanie 1 — Zwierzęta i głosy

```python-run
class Zwierze:
    def glos(self):
        return "Dźwięk zwierzęcia"


class Pies(Zwierze):
    def glos(self):
        return "Hau!"


class Kot(Zwierze):
    def glos(self):
        return "Miau!"


zwierzeta = [Pies(), Kot(), Zwierze()]
for zwierze in zwierzeta:
    print(zwierze.glos())
```

**Wyjaśnienie:** każda klasa potomna podaje własną wersję metody `glos()`. Pętla nie wymaga warunków zależnych od typu.

### Rozwiązanie 2 — Uczeń

```python-run
class Osoba:
    def __init__(self, imie):
        if not imie.strip():
            raise ValueError("Imię nie może być puste.")
        self.imie = imie

    def opis(self):
        return f"Osoba: {self.imie}"


class Uczen(Osoba):
    def __init__(self, imie, klasa):
        super().__init__(imie)
        self.klasa = klasa

    def opis(self):
        return super().opis() + f", klasa: {self.klasa}"


ola = Uczen("Ola", "2A")
print(ola.opis())
assert ola.imie == "Ola"
```

**Wyjaśnienie:** `super().__init__(imie)` zapisuje wspólne dane, a `super().opis()` wykorzystuje opis z `Osoba`.

### Rozwiązanie 3 — Rower

```python-run
class Pojazd:
    def __init__(self, marka):
        self.marka = marka


class Rower(Pojazd):
    def __init__(self, marka, liczba_biegow):
        super().__init__(marka)
        if type(liczba_biegow) is not int or liczba_biegow < 1:
            raise ValueError("Liczba biegów musi być dodatnia.")
        self.liczba_biegow = liczba_biegow

    def opis(self):
        return f"Rower {self.marka}: {self.liczba_biegow} biegów"


print(Rower("Romet", 7).opis())
```

**Wyjaśnienie:** `Rower` rozszerza `Pojazd` o nowe pole, ale nie powiela inicjalizacji marki. Walidacja wykonywana jest przed przypisaniem biegów.

### Rozwiązanie 4 — Figury

```python-run
class Figura:
    def pole(self):
        raise NotImplementedError("Określ pole w klasie potomnej.")


class Kwadrat(Figura):
    def __init__(self, bok):
        if bok <= 0:
            raise ValueError("Bok musi być dodatni.")
        self.bok = bok

    def pole(self):
        return self.bok ** 2


class Prostokat(Figura):
    def __init__(self, a, b):
        if a <= 0 or b <= 0:
            raise ValueError("Boki muszą być dodatnie.")
        self.a = a
        self.b = b

    def pole(self):
        return self.a * self.b


for figura in [Kwadrat(4), Prostokat(3, 5)]:
    print(figura.pole())
```

**Wyjaśnienie:** kod używający figur zna tylko metodę `pole()`. To konkretne obiekty odpowiadają za sposób obliczenia wyniku.

### Rozwiązanie 5 — Powiadomienia

```python-run
class Powiadomienie:
    def wyslij(self):
        raise NotImplementedError("Wybierz sposób wysyłania.")


class Email(Powiadomienie):
    def wyslij(self):
        return "E-mail wysłany"


class SMS(Powiadomienie):
    def wyslij(self):
        return "SMS wysłany"


for wiadomosc in [Email(), SMS()]:
    print(wiadomosc.wyslij())
```

**Wyjaśnienie:** `Email` i `SMS` nadpisują wspólne `wyslij()`. Lista przechowuje różne obiekty, a pętla wykonuje identyczne wywołanie.

### Rozwiązanie 6 — Produkt w promocji

```python-run
class Produkt:
    def __init__(self, nazwa, cena):
        if not nazwa.strip() or cena < 0:
            raise ValueError("Nieprawidłowy produkt.")
        self.nazwa = nazwa
        self._cena = cena

    def cena_koncowa(self):
        return self._cena


class ProduktPromocyjny(Produkt):
    def __init__(self, nazwa, cena, rabat):
        super().__init__(nazwa, cena)
        if not 0 <= rabat <= 100:
            raise ValueError("Rabat musi należeć do przedziału 0–100%.")
        self.rabat = rabat

    def cena_koncowa(self):
        return super().cena_koncowa() * (100 - self.rabat) / 100


print(f"{Produkt('Zeszyt', 10).cena_koncowa():.2f} zł")
print(f"{ProduktPromocyjny('Plecak', 100, 20).cena_koncowa():.2f} zł")
```

**Wyjaśnienie:** metoda potomna pobiera cenę przez `super().cena_koncowa()` i dopiero potem uwzględnia rabat. W prawdziwej aplikacji finansowej należałoby dodatkowo świadomie dobrać sposób reprezentowania i zaokrąglania kwot (np. `Decimal`); tu ćwiczymy dziedziczenie na prostych danych.

### Rozwiązanie 7 — Lampka

```python-run
class Urzadzenie:
    def __init__(self):
        self._wlaczone = False

    @property
    def wlaczone(self):
        return self._wlaczone

    def wlacz(self):
        self._wlaczone = True

    def wylacz(self):
        self._wlaczone = False


class Lampka(Urzadzenie):
    def opis(self):
        return "Lampka świeci" if self.wlaczone else "Lampka nie świeci"


lampka = Lampka()
print(lampka.opis())
lampka.wlacz()
print(lampka.opis())
```

**Wyjaśnienie:** `Lampka` dziedziczy zarówno właściwość `wlaczone`, jak i metody zmieniające stan. Nowa metoda wykorzystuje publiczną właściwość.

### Rozwiązanie 8 — Postacie

```python-run
class Postac:
    def akcja(self):
        raise NotImplementedError("Utwórz klasę konkretnej postaci.")


class Gracz(Postac):
    def akcja(self):
        return "Gracz zbiera monety"


class Potwor(Postac):
    def akcja(self):
        return "Potwór patroluje teren"


postacie = [Gracz(), Potwor(), Gracz()]
for postac in postacie:
    print(postac.akcja())
```

**Wyjaśnienie:** nie musimy pytać `if isinstance(postac, Gracz)`. Każdy obiekt umie wykonać `akcja()`.

### Rozwiązanie 9 — Bilety

```python-run
class Bilet:
    def __init__(self, cena):
        if cena < 0:
            raise ValueError("Cena nie może być ujemna.")
        self._cena = cena

    def cena_koncowa(self):
        return self._cena


class BiletUlgowy(Bilet):
    def cena_koncowa(self):
        return super().cena_koncowa() * 0.5


bilety = [Bilet(100), BiletUlgowy(100)]
for bilet in bilety:
    print(f"{bilet.cena_koncowa():.2f} zł")
```

**Wyjaśnienie:** cena początkowa i walidacja należą do klasy bazowej, natomiast sposób policzenia ulgi do potomnej.

### Rozwiązanie 10 — Rejestr kart

```python-run
class Karta:
    def __init__(self, numer, imie):
        if not numer or not imie.strip():
            raise ValueError("Numer i imię nie mogą być puste.")
        self.numer = numer
        self.imie = imie

    def opis(self):
        return f"{self.numer}: {self.imie}"


class KartaUcznia(Karta):
    def opis(self):
        return "Uczeń — " + super().opis()


class KartaNauczyciela(Karta):
    def opis(self):
        return "Nauczyciel — " + super().opis()


class Rejestr:
    def __init__(self):
        self._karty = {}

    def dodaj(self, karta):
        if not isinstance(karta, Karta):
            raise TypeError("To nie jest karta.")
        if karta.numer in self._karty:
            raise ValueError("Numer jest już zajęty.")
        self._karty[karta.numer] = karta

    def lista(self):
        return [k.opis() for k in self._karty.values()]


rejestr = Rejestr()
rejestr.dodaj(KartaUcznia("U1", "Ola"))
rejestr.dodaj(KartaNauczyciela("N1", "Jan"))
for opis in rejestr.lista():
    print(opis)
try:
    rejestr.dodaj(KartaUcznia("U1", "Maja"))
except ValueError as blad:
    print(blad)
```

**Wyjaśnienie:** `KartaUcznia` i `KartaNauczyciela` są rodzajami `Karta`. `Rejestr` nie jest kartą — przechowuje karty. To połączenie dziedziczenia, kompozycji i polimorfizmu.

### Rozwiązanie zadania dodatkowego — Transport

```python-run
class Transport:
    def __init__(self, stawka):
        if stawka < 0:
            raise ValueError("Stawka nie może być ujemna.")
        self.stawka = stawka

    def oplata(self, km):
        if km < 0:
            raise ValueError("Odległość nie może być ujemna.")
        return self.stawka * km


class Autobus(Transport):
    pass


class Taksowka(Transport):
    def oplata(self, km):
        return 5 + super().oplata(km)


for srodek in [Autobus(2), Taksowka(3)]:
    print(f"{srodek.oplata(4):.2f} zł")
```

**Wyjaśnienie:** klasa `Taksowka` nie przepisuje całego liczenia odległości. Korzysta z wyniku rodzica i dodaje opłatę początkową. `Autobus` nie potrzebuje własnej wersji metody.

## 21. Odpowiedzi do pytań „Co wyświetli ten program?”

| Pytanie | Wynik | Dlaczego? |
|---|---|---|
| 1 | `A` | `B` dziedziczy metodę `tekst()` i jej nie nadpisuje. |
| 2 | `B` | Nowa wersja w `B` przesłania metodę z `A`. |
| 3 | `AB` | `super().opis()` zwraca `A`, następnie dopisywane jest `B`. |
| 4 | `5` | Rodzic ustawia `2`, a potomek dodaje `3`. |
| 5 | Dwie linie: `a`, `b` | Obie klasy udostępniają `nazwa()`, mimo braku wspólnego rodzica w przykładzie. |
| 6 | `15` | Klasa potomna dziedziczy `__init__` i właściwość `saldo`. |

Jeżeli odpowiedź była inna, nie ucz się wyniku na pamięć. Wróć do danego programu i sprawdź **w jakiej klasie Python znajduje metodę** oraz czy `super()` było wywołane.

## 22. Słowniczek pojęć

| Pojęcie | Znaczenie |
|---|---|
| Dziedziczenie | Mechanizm pozwalający klasie potomnej korzystać z klas bazowych. |
| Klasa bazowa | Klasa, po której dziedziczy inna klasa. |
| Klasa potomna | Klasa rozszerzająca albo zmieniająca zachowanie klasy bazowej. |
| Nadpisywanie (*override*) | Zdefiniowanie w klasie potomnej własnej wersji metody. |
| `super()` | Narzędzie pozwalające odwołać się do kolejnej implementacji wynikającej z dziedziczenia. |
| Polimorfizm | Wspólne wywołanie operacji na obiektach mogących różnie ją wykonywać. |
| *Duck typing* | Praktyka używania obiektu na podstawie dostępnych operacji, bez konieczności wspólnego typu bazowego. |
| Kompozycja | Budowanie obiektu przez przechowywanie i wykorzystywanie innych obiektów. |
| `isinstance()` | Sprawdza, czy obiekt jest instancją podanej klasy lub jej potomka. |
| `NotImplementedError` | Wyjątek sygnalizujący brak implementacji danej operacji. |
| MRO | Kolejność szukania metod w hierarchii klas. |

## 23. Podsumowanie i sprawdzenie wiedzy

Po tej lekcji potrafisz już nie tylko stworzyć klasę, ale także **wybrać, jakie zachowania powinny być wspólne, a jakie charakterystyczne dla konkretnego obiektu**. Powinieneś rozumieć, że:

1. `class Potomek(Rodzic)` tworzy relację dziedziczenia.
2. Potomek korzysta z odziedziczonych metod, dopóki nie poda własnej wersji.
3. `super().__init__()` umożliwia ponowne wykorzystanie inicjalizacji rodzica.
4. Polimorfizm pozwala wywoływać np. `opis()` na różnych obiektach bez pisania osobnego `if` dla każdego typu.
5. Kompozycja jest lepsza tam, gdzie jeden obiekt **ma** drugi obiekt zamiast **być jego rodzajem**.
6. Po błędzie stan obiektu powinien nadal spełniać obowiązujące reguły.

### Mini-sprawdzian bez notatek

Zaprojektuj klasy `Instrument`, `Gitara` i `Pianino` z metodą `zagraj()`. Następnie napisz jedną pętlę, która uruchomi ją dla obu instrumentów. Wyjaśnij, dlaczego pętla nie musi wiedzieć, z którym instrumentem pracuje. Jeśli potrafisz to zrobić samodzielnie, możesz przejść dalej.

### Kolejny etap

**Poziom II — Lekcja 5 (15): Wygodne modele danych i dalsza organizacja klas.** Poznamy m.in. `dataclass` i przyjrzymy się sposobom ograniczania powtarzalnego kodu. Nie będziemy sztucznie wydłużać poziomu — zgodnie z ustaleniem planujemy łącznie **7 lekcji na Poziomie II (11–17)**.

---

*Materiał szkoleniowy — Python w praktyce, Poziom II, Lekcja 4 (14). Przykłady, projekt wieloplikowy i rozwiązania znajdują się także w paczce ZIP.*
