# Python w praktyce — Poziom II — Lekcja 1 (11)

**Poziom:** średniozaawansowany — początek poziomu II  
**Temat:** własne moduły i organizacja większych programów — jak podzielić program na współpracujące pliki  
**Czas:** około 60–90 minut (teoria i podstawowe ćwiczenia; projekt oraz trudniejsze zadania mogą wymagać dodatkowego spotkania)  
**Potrzebujesz:** Pythona 3 oraz edytora, np. Thonny lub Visual Studio Code.

> **Jak pracować z lekcją?** Każdy przykład twórz w oddzielnym folderze. Jeżeli przykład ma dwa pliki, utwórz oba, zapisz je i uruchom wskazany plik startowy. Nie wklejaj kodu wszystkich plików do jednego dokumentu. Po uruchomieniu zmieniaj jedną rzecz naraz. W paczce ZIP znajdziesz kompletne foldery z przykładami i rozwiązaniami.

## Czego nauczysz się w tej lekcji?

- rozumieć, czym jest własny moduł i jak Python odnajduje jego funkcje;
- dzielić program na kilka plików o określonych zadaniach;
- używać `import`, `from ... import ...` i `as`;
- wyjaśniać, kiedy wykonuje się kod w importowanym pliku;
- korzystać z `__name__` i `if __name__ == "__main__":`;
- rozpoznawać błędy importu i zależności cykliczne;
- pisać proste testy funkcji za pomocą `assert`;
- rozbudować książkę kontaktów z poprzednich lekcji, rozdzielając jej logikę, zapis i menu.

---

## 1. Przypomnienie z poziomu I — Python od zera

W lekcji 5 nauczyliśmy się tworzyć funkcje. W lekcji 6 używaliśmy `import math`, w lekcji 9 zapisywaliśmy dane w JSON-ie, a w lekcji 10 reagowaliśmy na błędy przez `try` i `except`.

Zacznijmy od programu, który mieści się w jednym pliku:


```python-run
def oblicz_pole(bok):
    return bok * bok

bok = 5
wynik = oblicz_pole(bok)
print(wynik)
```


Wynik: `25`.

`def` tworzy funkcję, `bok` jest jej parametrem, a `return` oddaje obliczoną wartość. `print()` wyświetla ją na ekranie. To dwie różne czynności.

Co jednak zrobić, jeśli mamy 40 funkcji, menu, odczyt pliku i zapis danych? Taki program w jednym pliku staje się trudny do czytania. Nie dlatego, że Python nie potrafi go uruchomić, lecz dlatego, że człowiekowi trudno odnaleźć odpowiedni fragment.

**Cel dzisiejszej lekcji:** rozdzielić obowiązki programu bez zmiany jego podstawowego działania.

---

## 2. Co to jest moduł?

Moduł to jednostka kodu, którą można zaimportować. W tej lekcji nasze własne moduły będą zwykłymi plikami `.py`. Istnieją też moduły wbudowane i inne rodzaje modułów, ale nie musimy ich teraz poznawać.

Kiedy pisaliśmy `import math`, Python udostępniał nam istniejący moduł. Teraz stworzymy własny plik i zrobimy dokładnie to samo.

Wyobraź sobie szkolny kalkulator: jeden plik zna wzory, drugi pyta o dane i wyświetla wynik.

```text
moj_kalkulator/
├── main.py
└── obliczenia.py
```

`main.py` to umowna nazwa pliku startowego — Python jej nie wymaga. `obliczenia.py` jest naszym modułem. Pliki muszą być zapisane w tym samym folderze dla zastosowanego tutaj prostego importu.

## 3. Pierwszy własny moduł — krok po kroku

1. Utwórz folder `moj_kalkulator`.
2. W nim utwórz plik `obliczenia.py` i zapisz pierwszy fragment.
3. W tym samym folderze utwórz `main.py` i zapisz drugi fragment.
4. Uruchom tylko `main.py` (w Thonny otwórz ten plik i naciśnij F5).

W terminalu po przejściu do folderu użyj `python main.py` (na niektórych systemach `python3 main.py`).


**Plik `obliczenia.py`:**


```python-run
def dodaj(a, b):
    return a + b

def kwadrat(liczba):
    return liczba ** 2
```


**Plik `main.py`:**


```python-run
import obliczenia

wynik = obliczenia.dodaj(3, 4)
print(wynik)
print(obliczenia.kwadrat(5))
```


**Wynik:**

```text
7
25
```

### Co robi każda linijka?

| Instrukcja | Co robi? | Dlaczego jest potrzebna? |
|---|---|---|
| `import obliczenia` | Udostępnia moduł pod nazwą `obliczenia`. | Bez niego nazwa modułu nie byłaby dostępna w `main.py`. |
| `obliczenia.dodaj(3, 4)` | Wywołuje funkcję z drugiego pliku. | Nie musimy przepisywać jej definicji do `main.py`. |
| `wynik = ...` | Zapisuje zwróconą wartość. | Możemy później wykorzystać ją w kolejnych działaniach. |
| `print(wynik)` | Wyświetla liczbę 7. | Funkcja `dodaj()` sama nic nie wypisuje. |
| `obliczenia.kwadrat(5)` | Oblicza kwadrat liczby 5. | Pokazuje, że moduł może udostępniać wiele funkcji. |

W nazwie importu **nie wpisujemy `.py`**. Kropka w `obliczenia.dodaj()` oznacza dostęp do nazwy `dodaj` wewnątrz modułu, a nie rozszerzenie pliku.

Przepływ wykonania:

```text
main.py → import obliczenia → Python przygotowuje funkcje z obliczenia.py
        → dodaj(3, 4) → return 7 → main.py zapisuje 7 → print(7)
```

**Spróbuj samodzielnie:** zmień argumenty na `10, 15`, następnie dopisz do modułu funkcję `odejmij(a, b)`. Wywołaj ją w `main.py`. Nie musisz dopisywać kolejnego importu.

---

## 4. Trzy sposoby importowania

### 4.1. Import całego modułu

`import obliczenia` pozwala korzystać z nazw przez `obliczenia.dodaj(...)`. To najbardziej czytelna forma na początku nauki.

### 4.2. Import wybranej funkcji

`from obliczenia import dodaj` udostępnia nazwę `dodaj` bez przedrostka `obliczenia.`. Nie oznacza to, że Python wykonuje tylko jedną definicję w pliku — cały moduł jest normalnie ładowany.

### 4.3. Nadanie krótszej nazwy — `as`

`import obliczenia as obl` udostępnia moduł pod nazwą `obl`. To nie zmienia nazwy pliku ani funkcji.


**Plik `obliczenia.py`:**


```python-run
def dodaj(a, b):
    return a + b

def odejmij(a, b):
    return a - b
```


**Plik `main.py`:**


```python-run
import obliczenia
from obliczenia import odejmij
import obliczenia as obl

print(obliczenia.dodaj(10, 2))
print(odejmij(10, 2))
print(obl.dodaj(3, 5))
```


Wynik: kolejno `12`, `8`, `8` (każda liczba w osobnym wierszu).

| Zapis | Wywołanie |
|---|---|
| `import obliczenia` | `obliczenia.dodaj(2, 3)` |
| `from obliczenia import dodaj` | `dodaj(2, 3)` |
| `import obliczenia as obl` | `obl.dodaj(2, 3)` |
| `from obliczenia import dodaj as suma` | `suma(2, 3)` |

W przykładzie celowo użyliśmy kilku sposobów naraz, aby zobaczyć różnice. W prawdziwym programie zwykle wybierz jeden odpowiedni sposób. Unikaj `from obliczenia import *`: trudniej wtedy ustalić, z którego pliku pochodzi dana nazwa.

## 5. Moduły mogą zawierać także stałe

Stała to wartość, której zgodnie z przyjętą zasadą nie powinniśmy zmieniać w trakcie pracy programu. W Pythonie zapis wielkimi literami jest umową między programistami, a nie techniczną blokadą zmiany.


**Plik `ustawienia.py`:**


```python-run
CENA_BILETU = 12
NAZWA_KINA = "Kino Szkolne"
```


**Plik `main.py`:**


```python-run
import ustawienia

liczba_biletow = 3
koszt = ustawienia.CENA_BILETU * liczba_biletow
print(ustawienia.NAZWA_KINA)
print(f"Do zapłaty: {koszt} zł")
```


Wynik:

```text
Kino Szkolne
Do zapłaty: 36 zł
```

Jeśli cena zmieni się na 15 zł, wystarczy poprawić `CENA_BILETU` w module. Nie zapisuj tej samej ceny osobno w każdym pliku. Ustawienia odczytywane podczas działania programu to inny temat — na razie mamy zwykłe stałe w kodzie.

---

## 6. Co dzieje się w chwili importowania pliku?

Python wykonuje kod najwyższego poziomu w module przy jego pierwszym normalnym imporcie w danym procesie, włączając definicje funkcji. Treść funkcji nie wykona się, dopóki jej nie wywołasz.


**Plik `pomoc.py`:**


```python-run
print("1. Ładowanie modułu")

def powitaj():
    print("3. Witaj!")
```


**Plik `main.py`:**


```python-run
import pomoc

print("2. Początek programu głównego")
pomoc.powitaj()
import pomoc
print("4. Koniec")
```


Wynik:

```text
1. Ładowanie modułu
2. Początek programu głównego
3. Witaj!
4. Koniec
```

Dlaczego komunikat z `pomoc.py` pojawił się przed komunikatem głównym? Bo Python wykonał `print()` podczas importu. Dlaczego drugi `import pomoc` nie wypisał komunikatu ponownie? Moduł został już załadowany i Python zwykle wykorzystuje tę samą instancję w ramach jednego procesu.

Jeśli zamkniesz program i uruchomisz go ponownie, moduł znów zostanie załadowany. To nie jest mechanizm zapisywania danych na dysku.

**Wniosek:** nie umieszczaj `input()`, menu ani zapisu plików bezpośrednio na najwyższym poziomie modułów pomocniczych. Sam import nie powinien niespodziewanie pytać o dane lub nadpisywać plików.

## 7. `__name__` — skąd Python wie, jak uruchomiono plik?

`__name__` to specjalna nazwa dostępna w module. Zwróć uwagę na dwa podkreślenia przed słowem `name` i dwa po nim.

- W zwykłym pliku uruchomionym bezpośrednio jako skrypt wartość to `"__main__"`.
- W importowanym pliku `narzedzia.py` wartość to zwykle `"narzedzia"` (w większych projektach może zawierać także nazwę pakietu).

Dlatego możemy sprawdzić, czy plik został uruchomiony bezpośrednio:


**Plik `narzedzia.py`:**


```python-run
def podwoj(liczba):
    return liczba * 2

if __name__ == "__main__":
    print("Próba modułu:", podwoj(5))
```


**Plik `main.py`:**


```python-run
import narzedzia

print("Wynik:", narzedzia.podwoj(7))
```


Uruchom `narzedzia.py`. Wynik: `Próba modułu: 10`.

Uruchom `main.py`. Wynik: `Wynik: 14`.

W drugim przypadku testowy `print()` z `narzedzia.py` nie wykonał się, ponieważ warunek był fałszywy. Funkcja `podwoj()` nadal jest dostępna, gdyż zdefiniowaliśmy ją **poza** warunkiem.

### Dlaczego stosujemy funkcję `main()`?

W większym pliku dobrze jest zamknąć kod startowy we własnej funkcji, a potem wywołać ją tylko w odpowiedniej sytuacji.


```python-run
def main():
    print("Start programu")

if __name__ == "__main__":
    main()
```


`main()` to zwyczajna funkcja. Sama nazwa nie sprawia, że zostanie automatycznie uruchomiona. Robimy to jawnie w ostatniej linijce. Dzięki temu możemy później zaimportować funkcje z pliku startowego bez niechcianego uruchamiania całej aplikacji.

---

## 8. Jak podzielić program na sensowne części?

Pomyśl o obowiązkach, nie o liczbie linijek. Każdy plik ma mieć jasno określony cel.

| Plik | Odpowiedzialność |
|---|---|
| `main.py` | Pobieranie danych, menu, komunikacja z użytkownikiem. |
| `obliczenia.py` | Obliczenia oraz zwracanie wyników. |
| `walidacja.py` | Sprawdzanie poprawności danych, jeśli jest tego dużo. |
| `magazyn.py` | Odczyt i zapis plików. |
| `testy.py` | Automatyczne sprawdzanie funkcji. |

Nie musisz tworzyć wszystkich tych plików za każdym razem. Gdy program ma trzy linijki, jeden plik wystarczy. Zbyt drobny podział również utrudnia czytanie.

### Przykład: przelicznik temperatury

Wzór matematyczny na temperaturę w stopniach Fahrenheita to `C × 9 / 5 + 32`. Funkcja ma wykonać jedynie obliczenia. Program główny zajmie się pytaniem użytkownika oraz błędami danych wejściowych.


**Plik `przeliczenia.py`:**


```python-run
def celsius_na_fahrenheit(celsius):
    return celsius * 9 / 5 + 32
```


**Plik `main.py`:**


```python-run
from przeliczenia import celsius_na_fahrenheit

def main():
    try:
        temperatura = float(input("Temperatura w °C: "))
    except ValueError:
        print("Podaj liczbę.")
        return

    wynik = celsius_na_fahrenheit(temperatura)
    print(f"Temperatura w °F: {wynik:.2f}")

if __name__ == "__main__":
    main()
```


Dla `20` wynik to `Temperatura w °F: 68.00`. Dla `abc` otrzymamy `Podaj liczbę.`.

Zwróć uwagę na `return` bez wartości w `main()`. Kończy wykonywanie tej funkcji (zwraca `None`), więc program nie przechodzi do obliczeń, kiedy dane są błędne. W tej wersji nie dodajemy pętli ponawiającej pytanie — skupiamy się na podziale odpowiedzialności.

W module `przeliczenia.py` nie ma `input()` ani `print()`. Dzięki temu można użyć tej samej funkcji w innym programie, np. aplikacji pogodowej, oraz w testach.

## 9. Pierwsze testy funkcji — po co nam `assert`?

Dotychczas uruchamialiśmy program i ręcznie sprawdzaliśmy wynik. Teraz napiszemy plik, który sam porówna wynik funkcji z oczekiwaną liczbą.

`assert warunek` oznacza: oczekuję, że warunek jest prawdziwy. Jeżeli jest fałszywy, Python w zwykłym trybie pracy zgłosi `AssertionError`.


```python-run
assert 2 + 2 == 4
print("Sprawdzenie zakończone poprawnie.")
```


Pierwsza linijka niczego nie wypisuje — sprawdza warunek. Druga linijka wykona się, jeżeli sprawdzenie się powiedzie.

Jeśli zmienisz `4` na `5`, otrzymasz błąd `AssertionError` i dalsza instrukcja nie zostanie wykonana. Możesz dopisać komunikat, np. `assert 2 + 2 == 4, "Niepoprawny wynik"`.

### Testowanie własnego modułu


**Plik `obliczenia.py`:**


```python-run
def pole_prostokata(a, b):
    return a * b

def srednia(oceny):
    if len(oceny) == 0:
        raise ValueError("Brak ocen")
    return sum(oceny) / len(oceny)
```


**Plik `testy.py`:**


```python-run
from obliczenia import pole_prostokata, srednia

assert pole_prostokata(3, 4) == 12
assert pole_prostokata(0, 5) == 0
assert srednia([2, 4, 6]) == 4

try:
    srednia([])
except ValueError:
    print("Pusta lista: poprawnie zgłoszono błąd")
else:
    raise AssertionError("Oczekiwano ValueError")

print("Wszystkie testy zakończone poprawnie.")
```


Uruchom `testy.py`. Wynik:

```text
Pusta lista: poprawnie zgłoszono błąd
Wszystkie testy zakończone poprawnie.
```

Testujemy zwykłe dane, wartość graniczną (zero) oraz błędne dane (pusta lista). W ostatnim przypadku `else` wykona się, jeśli funkcja nie zgłosi oczekiwanego wyjątku, a wtedy sami zgłaszamy niepowodzenie testu.

**Eksperyment:** w `obliczenia.py` zamień mnożenie na dodawanie. Uruchom testy ponownie. Pierwszy test powinien się zatrzymać, ponieważ `3 + 4` daje 7 zamiast 12. Przywróć prawidłowy wzór i uruchom testy jeszcze raz.

Uwaga: `assert` służy tutaj do nauki testowania. Python może pominąć instrukcje `assert` po uruchomieniu z opcją `-O`. Nie używaj ich zamiast `if` i `raise` do sprawdzania danych użytkownika. Programy uruchamiaj bez `-O`. Profesjonalne narzędzia testowe poznamy później.

---

## 10. Typowe błędy początkujących

| Objaw | Prawdopodobna przyczyna | Co zrobić? |
|---|---|---|
| `ModuleNotFoundError: No module named 'obliczenia'` | Błędna nazwa lub niewłaściwe położenie pliku. | Sprawdź nazwę i folder pliku startowego. |
| `ImportError: cannot import name ...` | Nazwa funkcji nie istnieje w module lub import cykliczny. | Sprawdź pisownię oraz zależności. |
| `AttributeError` po `obliczenia.dodaj(...)` | W module nie ma takiej nazwy. | Sprawdź definicję i nazwę rzeczywiście wczytanego modułu. |
| `NameError` przy `dodaj(...)` | Użyto `import obliczenia` bez przedrostka. | Napisz `obliczenia.dodaj(...)` lub zastosuj `from`. |
| Program pyta o dane przy samym imporcie. | `input()` stoi na najwyższym poziomie importowanego pliku. | Umieść go w funkcji i zastosuj warunek `__name__`. |

### 10.1. Nie nazywaj własnego pliku tak samo jak standardowy moduł

Nie twórz w przykładach plików o nazwach `math.py`, `json.py`, `csv.py` lub `random.py`. Python może odnaleźć Twój plik zamiast standardowego modułu. Jeśli dojdzie do takiej sytuacji, zmień nazwę swojego pliku i uruchom program od nowa (w Thonny można zrestartować interpreter). Ewentualny katalog `__pycache__` to pamięć podręczna tworzona przez Pythona — nie trzeba go edytować, ani zazwyczaj usuwać.

### 10.2. Zależność cykliczna

Wyobraź sobie złą organizację:

```text
main.py ──import──> obliczenia.py
               <──import──
```

Jeżeli oba pliki próbują użyć nazw drugiego zanim skończył się jego import, może powstać błąd związany z częściowo zainicjalizowanym modułem. Nie każdy cykl musi od razu wywołać błąd, ale początkującemu trudno kontrolować takie zależności.

**Rozwiązanie:** moduł obliczeń nie powinien importować programu głównego. Jeśli oba potrzebują wspólnej funkcji, przenieś ją do trzeciego modułu lub przekaż potrzebne dane jako parametr.

### 10.3. Dwa różne foldery

W naszych przykładach pliki `.py` znajdują się razem. Przy normalnym uruchamianiu skryptu Python szuka modułów m.in. w katalogu tego skryptu. Natomiast `open("kontakty.json")` odwołuje się do bieżącego katalogu roboczego, który nie zawsze jest katalogiem skryptu. To dwie różne rzeczy! W projekcie poniżej ustawimy ścieżkę danych jawnie.

---

## 11. Projekt główny — książka kontaktów podzielona na moduły

W poprzednich lekcjach powstała książka kontaktów zapisująca dane do JSON-a i reagująca na uszkodzony plik. Teraz napiszemy jej uporządkowaną wersję. Nie dodamy jeszcze klas, bazy danych ani bibliotek zewnętrznych.

Chcemy, żeby program potrafił:

- dodawać lub zmieniać kontakt;
- wyszukiwać kontakt po imieniu;
- wyświetlać wszystkie kontakty;
- usuwać wpis;
- zapamiętywać dane po zamknięciu;
- przerwać start przy uszkodzonym pliku zamiast nadpisywać go pustymi danymi.

### 11.1. Plan folderu

```text
08_ksiazka_kontaktow/
├── main.py        # menu i sterowanie
├── kontakty.py    # operacje na słowniku
├── magazyn.py     # odczyt i zapis JSON
├── testy.py       # testy logiki
└── kontakty.json # powstanie po pierwszym udanym zapisie
```

Strzałka oznacza „importuje”:

```text
main.py ───────> kontakty.py
   │
   └───────────> magazyn.py ───────> json, pathlib

testy.py ──────> kontakty.py
```

Żaden moduł pomocniczy nie importuje `main.py`. Dzięki temu funkcje kontaktów można przetestować bez uruchamiania menu.

### 11.2. Pełne pliki projektu

Poniżej najpierw moduł logiki, następnie moduł zapisu, plik główny i testy. Utwórz cztery pliki dokładnie w tej samej lokalizacji.


**Plik `kontakty.py`:**


```python-run
def dodaj_kontakt(baza, imie, telefon):
    imie = imie.strip()
    telefon = telefon.strip()
    if not imie or not telefon:
        raise ValueError("Imię i telefon nie mogą być puste.")
    baza[imie] = telefon

def znajdz_kontakt(baza, imie):
    return baza.get(imie.strip())

def usun_kontakt(baza, imie):
    imie = imie.strip()
    if imie in baza:
        del baza[imie]
        return True
    return False
```


**Plik `magazyn.py`:**


```python-run
import json
from pathlib import Path

def wczytaj(sciezka):
    try:
        with open(sciezka, "r", encoding="utf-8") as plik:
            dane = json.load(plik)
    except FileNotFoundError:
        return {}

    if not isinstance(dane, dict):
        raise ValueError("Oczekiwano słownika kontaktów.")
    for imie, telefon in dane.items():
        if not isinstance(imie, str) or not isinstance(telefon, str):
            raise ValueError("Imiona i telefony muszą być tekstem.")
        if not imie.strip() or not telefon.strip():
            raise ValueError("Pusty kontakt w pliku.")
    return dane

def zapisz(sciezka, dane):
    sciezka = Path(sciezka)
    tymczasowy = sciezka.with_name(sciezka.name + ".tmp")
    with open(tymczasowy, "w", encoding="utf-8") as plik:
        json.dump(dane, plik, ensure_ascii=False, indent=2)
    tymczasowy.replace(sciezka)
```


**Plik `main.py`:**


```python-run
from pathlib import Path
import kontakty
import magazyn

SCIEZKA = Path(__file__).resolve().parent / "kontakty.json"

def pokaz_menu():
    print("\n=== KSIĄŻKA KONTAKTÓW ===")
    print("1. Dodaj lub zmień kontakt")
    print("2. Znajdź kontakt")
    print("3. Pokaż kontakty")
    print("4. Usuń kontakt")
    print("5. Zakończ")

def main():
    try:
        baza = magazyn.wczytaj(SCIEZKA)
    except (OSError, ValueError) as blad:
        print(f"Nie można wczytać danych: {blad}")
        print("Program kończy pracę bez zapisywania.")
        return

    while True:
        pokaz_menu()
        wybor = input("Wybierz opcję: ").strip()

        if wybor == "1":
            imie = input("Imię: ")
            telefon = input("Telefon: ")
            nowa_baza = baza.copy()
            try:
                kontakty.dodaj_kontakt(nowa_baza, imie, telefon)
                magazyn.zapisz(SCIEZKA, nowa_baza)
            except (ValueError, OSError) as blad:
                print(f"Nie zapisano zmiany: {blad}")
            else:
                baza = nowa_baza
                print("Kontakt zapisany.")
        elif wybor == "2":
            imie = input("Imię: ")
            telefon = kontakty.znajdz_kontakt(baza, imie)
            if telefon is None:
                print("Nie znaleziono kontaktu.")
            else:
                print(f"Telefon: {telefon}")
        elif wybor == "3":
            if not baza:
                print("Brak kontaktów.")
            for imie, telefon in baza.items():
                print(f"{imie}: {telefon}")
        elif wybor == "4":
            imie = input("Imię do usunięcia: ")
            nowa_baza = baza.copy()
            if not kontakty.usun_kontakt(nowa_baza, imie):
                print("Nie znaleziono kontaktu.")
                continue
            try:
                magazyn.zapisz(SCIEZKA, nowa_baza)
            except OSError as blad:
                print(f"Nie usunięto kontaktu: {blad}")
            else:
                baza = nowa_baza
                print("Kontakt usunięty.")
        elif wybor == "5":
            print("Do zobaczenia!")
            break
        else:
            print("Nieznana opcja.")

if __name__ == "__main__":
    main()
```


**Plik `testy.py`:**


```python-run
from kontakty import dodaj_kontakt, znajdz_kontakt, usun_kontakt

baza = {}
dodaj_kontakt(baza, " Ola ", "0123")
assert znajdz_kontakt(baza, "Ola") == "0123"
dodaj_kontakt(baza, "Ola", "456")
assert znajdz_kontakt(baza, "Ola") == "456"
assert znajdz_kontakt(baza, "Jan") is None
assert usun_kontakt(baza, "Ola") is True
assert usun_kontakt(baza, "Ola") is False
assert baza == {}

try:
    dodaj_kontakt(baza, " ", "123")
except ValueError:
    assert baza == {}
else:
    raise AssertionError("Puste imię powinno zostać odrzucone")

print("Testy kontaktów zakończone poprawnie.")
```


### 11.3. Jak działa `kontakty.py`?

`dodaj_kontakt()` otrzymuje słownik `baza`, imię i telefon. `strip()` usuwa białe znaki z początku i końca tekstu. `if not imie or not telefon` wykrywa pusty tekst. `raise` zgłasza problem do kodu, który wywołał funkcję. Jeśli dane są prawidłowe, `baza[imie] = telefon` aktualizuje przekazany słownik.

Nie potrzebujemy `return baza`: słownik jest modyfikowalny, a parametr odwołuje się do tego samego obiektu, który przekazano funkcji. `znajdz_kontakt()` zwraca tekst albo `None`; `usun_kontakt()` zwraca `True`, jeśli usunęła element, lub `False`, gdy go nie ma. Każda funkcja ma jedno wyraźne zadanie.

### 11.4. Jak działa `magazyn.py`?

`wczytaj()` próbuje otworzyć plik. Brak pliku oznacza nową książkę, więc zwracamy `{}`. Nie łapiemy tutaj wszystkich błędów: uszkodzony JSON, błędny typ danych lub brak uprawnień powinny dotrzeć do programu głównego.

`isinstance(dane, dict)` sprawdza, czy odczytana wartość jest słownikiem. Sam poprawny JSON nie wystarcza — np. `[]` to poprawny JSON, ale nie jest książką kontaktów. Sprawdzamy też typ i niepustość imion oraz telefonów. Telefon musi pozostać tekstem, żeby zachować początkowe zero lub `+`.

`zapisz()` tworzy plik tymczasowy `kontakty.json.tmp`. Dopiero po jego poprawnym zapisaniu i zamknięciu `replace()` zastępuje właściwy plik. To ogranicza ryzyko obcięcia istniejących danych przy nieudanym zapisie. Nie jest to pełny system kopii zapasowych ani rozwiązanie dla kilku jednoczesnych uruchomień. Przykład jest przeznaczony dla jednego lokalnego procesu; po awarii może pozostać plik `.tmp`.

### 11.5. Nowy element: `Path` i `__file__`

`pathlib` to standardowy moduł Pythona do pracy ze ścieżkami. Nie instalujemy go osobno.

| Fragment | Znaczenie |
|---|---|
| `__file__` | Ścieżka aktualnego pliku źródłowego (tutaj `main.py`). |
| `Path(__file__)` | Zamienia ścieżkę na obiekt, z którym wygodnie pracować. |
| `.resolve()` | Wyznacza ścieżkę bezwzględną. |
| `.parent` | Wybiera katalog zawierający plik. |
| `/ "kontakty.json"` | Dołącza nazwę pliku do ścieżki katalogu. Tutaj `/` nie oznacza dzielenia. |
| `.with_name(...)` | Tworzy ścieżkę w tym samym katalogu, ale z inną nazwą pliku. |

W efekcie dane znajdą się obok `main.py`, niezależnie od katalogu, z którego uruchomimy skrypt. Na razie wystarczy zrozumieć tę jedną linijkę, nie trzeba znać całego `pathlib`.

### 11.6. Dlaczego używamy `baza.copy()`?

Jeżeli zmodyfikujemy słownik w pamięci, a zapis nie powiedzie się, stan programu może różnić się od pliku na dysku. Dlatego najpierw tworzymy kopię, modyfikujemy ją i próbujemy zapisać. Dopiero po sukcesie przypisujemy `baza = nowa_baza`.

Przykład:

```text
baza          = {"Ola": "0123"}
nowa_baza     = kopia bazy
nowa_baza     = {"Ola": "456"}
zapis udany  → baza wskazuje nową wersję
zapis błędny → baza pozostaje starą wersją
```

Kopia przez `.copy()` jest płytka, ale w naszym słowniku wartości są zwykłymi napisami, dlatego wystarcza. Dla zagnieżdżonych list sytuacja mogłaby wyglądać inaczej.

### 11.7. Przebieg uruchomienia i próby

Uruchom `main.py` i wybierz 1. Podaj `Ola` i `012345678`. Zakończ opcją 5. Otwórz `kontakty.json` — zobaczysz:

```json
{
  "Ola": "012345678"
}
```

Uruchom ponownie program i wybierz 2, wpisz Ola. Powinien wyświetlić `Telefon: 012345678`. Zmień numer przez opcję 1, sprawdź opcję 3, usuń przez 4.

**Test ochrony danych:** wykonaj kopię swojego pliku, następnie w testowym folderze wpisz do JSON-a np. sam znak `{`. Uruchom program. Powinien zgłosić błąd i zakończyć pracę bez zapisywania. Przywróć kopię. Takie próby wykonuj wyłącznie na danych testowych.

Uruchom także `testy.py`. Nie wymaga on przygotowania pliku JSON i nie wyświetla menu. Sprawdza funkcje logiki niezależnie od zapisu.

---

## 12. Dobre nawyki podczas tworzenia większych programów

- Wybieraj nazwy plików i funkcji, które mówią, do czego służą (małe litery, podkreślenia, bez spacji).
- Trzymaj `import` na początku pliku.
- Przekazuj dane do funkcji przez parametry; nie importuj `main.py`, aby uzyskać jego zmienne.
- Oddzielaj pobieranie i wyświetlanie danych od obliczeń oraz zapisu.
- Uruchamiaj małe testy po każdej zmianie.
- Nie przechowuj w module pomocniczym kodu, który bez pytania nadpisuje pliki przy imporcie.

## 13. Sprawdź, czy rozumiesz pojęcia

Odpowiedz własnymi słowami: co oznacza moduł? Dlaczego import nie zawiera `.py`? Co się stanie, jeżeli moduł zawiera `print()` poza funkcją? Dlaczego testy łatwiej napisać dla funkcji, która zwraca wynik, zamiast pytać użytkownika o dane? Czy nazwa `main.py` jest obowiązkowa?

Jeżeli nie wiesz, wróć do rozdziałów 2–9. Nie przechodź do projektu, dopóki nie potrafisz samodzielnie utworzyć dwóch współpracujących plików.

---

## 14. Zadania do samodzielnego wykonania

Każde zadanie wykonaj w osobnym folderze. Podano wymagane nazwy plików — zachowaj je, aby import działał. Nie zaglądaj jeszcze do rozwiązań. Po każdym zadaniu uruchom program co najmniej dwa razy z różnymi danymi (tam, gdzie są dane wejściowe).


### Zadanie 1 — Dwa działania (podstawowe)

Utwórz `dzialania.py` z funkcjami `dodaj(a, b)` i `odejmij(a, b)`. W `main.py` zaimportuj moduł i dla 9 oraz 4 wypisz sumę i różnicę.

**Przykład wyniku:** 13 i 5 w osobnych wierszach.

**Podpowiedź:** W obu funkcjach użyj `return`; wywołaj je przez nazwę modułu.


### Zadanie 2 — Pole prostokąta (podstawowe)

W `figury.py` utwórz funkcję `pole(a, b)`. W `main.py` użyj `from figury import pole`, pobierz dwie dodatnie długości (liczby rzeczywiste) i wypisz pole do dwóch miejsc. Przy niepoprawnej liczbie lub niedodatnim boku wyświetl komunikat.

**Przykład wyniku:** Dla 3 i 2.5: `Pole: 7.50`.

**Podpowiedź:** Do pobrania liczb użyj `float()` i `try/except ValueError`.


### Zadanie 3 — Stała cena (podstawowe)

W `cennik.py` zapisz `CENA = 8`. W `main.py` zaimportuj moduł jako `c`, pobierz całkowitą nieujemną liczbę biletów i wyświetl koszt. Odrzuć dane błędne i ujemne.

**Przykład wyniku:** Dla 4: `Koszt: 32 zł`.

**Podpowiedź:** Użyj `import cennik as c`.


### Zadanie 4 — Powitanie bez efektów ubocznych (podstawowe)

W `powitania.py` zdefiniuj `powitaj(imie)` zwracającą napis `Cześć, IMIĘ!`. Dodaj bezpośrednią demonstrację dla Oli, ale tylko gdy uruchomisz ten plik. W `main.py` zaimportuj funkcję i wypisz powitanie Jana.

**Przykład wyniku:** `powitania.py`: Cześć, Ola!; `main.py`: Cześć, Jan! (bez Oli).

**Podpowiedź:** Wykorzystaj `if __name__ == "__main__":`.


### Zadanie 5 — Bezpieczne dzielenie (średnie)

W `obliczenia.py` napisz `podziel(a, b)` zwracającą iloraz. Gdy b wynosi 0, zgłoś `ValueError` z własnym komunikatem. W `main.py` pobierz dwie liczby rzeczywiste i obsłuż błędny wpis oraz wyjątek z funkcji. Dla poprawnych danych wypisz wynik.

**Przykład wyniku:** 8 i 2 → 4.0; 8 i 0 → komunikat o zerze.

**Podpowiedź:** Funkcja nie powinna używać `input()`.


### Zadanie 6 — Sinus w osobnym pliku (średnie)

W `trygonometria.py` utwórz funkcję `sin_stopnie(kat)` przyjmującą stopnie. W module użyj `math`. W `main.py` wypisz tabelę dla 0, 30, 60 i 90 stopni z dokładnością do czterech miejsc.

**Przykład wyniku:** 30°: 0.5000; 90°: 1.0000.

**Podpowiedź:** W funkcji najpierw przelicz stopnie na radiany.


### Zadanie 7 — Pierwsze własne testy (średnie)

W `liczby.py` napisz `czy_parzysta(liczba)` zwracającą bool. W `testy.py` sprawdź `0`, `2`, `3`, `-4` i `-3`. Po wszystkich sprawdzeniach wypisz komunikat.

**Przykład wyniku:** Wszystkie testy zakończone poprawnie.

**Podpowiedź:** Reszta z dzielenia przez 2 ma wynosić 0.


### Zadanie 8 — Średnia ocen i test błędu (średnie)

W `oceny.py` zdefiniuj `srednia(lista)` zwracającą średnią; dla pustej listy zgłoś `ValueError`. W `testy.py` sprawdź listy [2, 4, 6], [5] oraz pustą. Jeśli pusta lista nie wywoła wyjątku, test ma się nie powieść.

**Przykład wyniku:** Średnie 4.0 i 5.0; wszystkie testy poprawne.

**Podpowiedź:** Do sprawdzenia wyjątku użyj `try/except/else`.


### Zadanie 9 — Lista zakupów z JSON (trudniejsze)

W `magazyn.py` przygotuj funkcje `wczytaj(sciezka)` i `zapisz(sciezka, dane)`. Brak pliku ma oznaczać pustą listę. Odrzuć uszkodzony JSON i dane inne niż lista napisów. W `main.py` wczytaj listę, zapytaj o jeden produkt, dodaj niepusty wpis i zapisz obok skryptu w `zakupy.json`. Pokaż pełną listę. Przy błędzie odczytu zakończ bez zapisu.

**Przykład wyniku:** Po uruchomieniach z mleko i chleb plik zawiera oba produkty.

**Podpowiedź:** Zastosuj `Path(__file__).resolve().parent` i `try/except`.


### Zadanie 10 — Kalkulator w trzech plikach (trudniejsze)

Stwórz `dzialania.py` (dodawanie i odejmowanie), `testy.py` (co najmniej 4 sprawdzenia, w tym liczby ujemne) i `main.py` (menu wyboru +, -, x do zakończenia, pobieranie dwóch liczb całkowitych, obsługa niepoprawnych danych, pętla do zakończenia). Zaimportuj funkcje bez uruchamiania menu.

**Przykład wyniku:** + oraz 8 i 2 → 10; - oraz 8 i 2 → 6. x kończy program.

**Podpowiedź:** Użyj `while True`, `break`, `continue` i warunku startowego.


### Zadanie dodatkowe — Mały dziennik ocen

Podziel program na `oceny.py`, `main.py` i `testy.py`. Moduł ocen ma obliczać średnią listy ocen oraz zwracać komunikat `"zaliczono"` dla średniej co najmniej 3.0, w przeciwnym razie `"do poprawy"`. Przy pustej liście lub ocenie poza zakresem 1–6 zgłoś `ValueError`. Przyjmij oceny całkowite.

Program główny pobiera trzy oceny, wyświetla średnią do dwóch miejsc i komunikat; obsługuje nieprawidłowe dane. Testy powinny sprawdzać zwykłe dane, próg 3.0, wartości 1 i 6, pustą listę i ocenę 7. Nie jest potrzebny zapis do pliku.

Przykład: 2, 3, 4 → `Średnia: 3.00`, `zaliczono`.

---

## 15. Co wyświetli ten program? — sprawdź rozumienie

Każde pytanie jest niezależne. Nie uruchamiaj kodu od razu: najpierw zapisz swój przewidywany wynik.

### Pytanie 1

Plik `modul.py`:


```python
def suma(a, b):
    return a + b
```


Plik `main.py`:


```python
import modul
print(modul.suma(2, 8))
```


### Pytanie 2

Plik `modul.py`:


```python
print("A")
def pokaz():
    print("B")
```


Plik `main.py`:


```python
import modul
print("C")
modul.pokaz()
```


### Pytanie 3

Plik `modul.py`:


```python
def wynik():
    return 5

if __name__ == "__main__":
    print("Test")
```


Plik `main.py`:


```python
from modul import wynik
print(wynik() * 2)
```


### Pytanie 4

Moduł `modul.py` zawiera poprawnie zdefiniowaną funkcję `wynik()`. Co się stanie po uruchomieniu `main.py` w świeżym procesie?


```python
import modul as m
print(wynik())
```


### Pytanie 5


```python
assert 3 * 2 == 6
print("Pierwszy")
assert 2 + 2 == 5
print("Drugi")
```


### Pytanie 6

Plik `modul.py`:


```python
def sprawdz(x):
    if x < 0:
        raise ValueError("Ujemna")
    return x * 2
```


Plik `main.py`:


```python
from modul import sprawdz

try:
    print(sprawdz(-1))
except ValueError:
    print("Błąd")
print("Koniec")
```


---

## 16. Rozwiązania zadań — zajrzyj po samodzielnej próbie

Poniższe rozwiązania nie są jedynymi poprawnymi. Jeśli Twój program działa zgodnie z wymaganiami i ma czytelny podział na pliki, może być równie dobry. Porównuj przede wszystkim odpowiedzialności modułów.


### Rozwiązanie zadania 1 — Dwa działania


**Plik `dzialania.py`:**


```python-run
def dodaj(a, b):
    return a + b

def odejmij(a, b):
    return a - b
```


**Plik `main.py`:**


```python-run
import dzialania

print(dzialania.dodaj(9, 4))
print(dzialania.odejmij(9, 4))
```


**Wyjaśnienie:** W module znajdują się wzory, a wyświetlanie jest w pliku głównym. Kropka wskazuje, z którego modułu korzystamy.

**Sprawdź:** 13 i 5 w osobnych wierszach.


### Rozwiązanie zadania 2 — Pole prostokąta


**Plik `figury.py`:**


```python-run
def pole(a, b):
    return a * b
```


**Plik `main.py`:**


```python-run
from figury import pole
import math

try:
    a = float(input("Bok a: "))
    b = float(input("Bok b: "))
    if not math.isfinite(a) or not math.isfinite(b) or a <= 0 or b <= 0:
        print("Podaj dodatnie, skończone długości.")
    else:
        print(f"Pole: {pole(a, b):.2f}")
except ValueError:
    print("Podaj liczby.")
```


**Wyjaśnienie:** Import wybranej funkcji pozwala wywołać `pole()` bez przedrostka. `math.isfinite()` dodatkowo odrzuca nieskończoność i NaN (specjalne wartości liczbowe).

**Sprawdź:** Dla 3 i 2.5: `Pole: 7.50`.


### Rozwiązanie zadania 3 — Stała cena


**Plik `cennik.py`:**


```python-run
CENA = 8
```


**Plik `main.py`:**


```python-run
import cennik as c

try:
    ile = int(input("Liczba biletów: "))
    if ile < 0:
        print("Liczba nie może być ujemna.")
    else:
        print(f"Koszt: {ile * c.CENA} zł")
except ValueError:
    print("Podaj liczbę całkowitą.")
```


**Wyjaśnienie:** Cena jest w jednym miejscu, a alias `c` stanowi krótszą nazwę modułu.

**Sprawdź:** Dla 4: `Koszt: 32 zł`.


### Rozwiązanie zadania 4 — Powitanie bez efektów ubocznych


**Plik `powitania.py`:**


```python-run
def powitaj(imie):
    return f"Cześć, {imie}!"

if __name__ == "__main__":
    print(powitaj("Ola"))
```


**Plik `main.py`:**


```python-run
from powitania import powitaj

print(powitaj("Jan"))
```


**Wyjaśnienie:** Warunek chroni demonstrację przed wykonaniem podczas importowania. Definicja funkcji musi znajdować się poza warunkiem.

**Sprawdź:** `powitania.py`: Cześć, Ola!; `main.py`: Cześć, Jan! (bez Oli).


### Rozwiązanie zadania 5 — Bezpieczne dzielenie


**Plik `obliczenia.py`:**


```python-run
def podziel(a, b):
    if b == 0:
        raise ValueError("Nie można dzielić przez zero.")
    return a / b
```


**Plik `main.py`:**


```python-run
from obliczenia import podziel

try:
    a = float(input("Pierwsza liczba: "))
    b = float(input("Druga liczba: "))
except ValueError:
    print("Podaj poprawne liczby.")
else:
    try:
        print(podziel(a, b))
    except ValueError as blad:
        print(blad)
```


**Wyjaśnienie:** Pierwsza obsługa błędu dotyczy konwersji wejścia, druga dzielenia. Dzięki oddzieleniu można podać czytelne komunikaty.

**Sprawdź:** 8 i 2 → 4.0; 8 i 0 → komunikat o zerze.


### Rozwiązanie zadania 6 — Sinus w osobnym pliku


**Plik `trygonometria.py`:**


```python-run
import math

def sin_stopnie(kat):
    radiany = math.radians(kat)
    return math.sin(radiany)
```


**Plik `main.py`:**


```python-run
from trygonometria import sin_stopnie

for kat in range(0, 91, 30):
    print(f"{kat}°: {sin_stopnie(kat):.4f}")
```


**Wyjaśnienie:** Moduł sam importuje `math`, ponieważ sam z niego korzysta. `main.py` nie musi znać wzoru ani sposobu konwersji.

**Sprawdź:** 30°: 0.5000; 90°: 1.0000.


### Rozwiązanie zadania 7 — Pierwsze własne testy


**Plik `liczby.py`:**


```python-run
def czy_parzysta(liczba):
    return liczba % 2 == 0
```


**Plik `testy.py`:**


```python-run
from liczby import czy_parzysta

assert czy_parzysta(0) is True
assert czy_parzysta(2) is True
assert czy_parzysta(3) is False
assert czy_parzysta(-4) is True
assert czy_parzysta(-3) is False
print("Wszystkie testy zakończone poprawnie.")
```


**Wyjaśnienie:** Testy obejmują liczby dodatnie, ujemne i zero. `is True` oraz `is False` sprawdzają tu konkretną wartość typu bool.

**Sprawdź:** Wszystkie testy zakończone poprawnie.


### Rozwiązanie zadania 8 — Średnia ocen i test błędu


**Plik `oceny.py`:**


```python-run
def srednia(lista):
    if not lista:
        raise ValueError("Brak ocen.")
    return sum(lista) / len(lista)
```


**Plik `testy.py`:**


```python-run
from oceny import srednia

assert srednia([2, 4, 6]) == 4.0
assert srednia([5]) == 5.0
try:
    srednia([])
except ValueError:
    print("Oczekiwany wyjątek wystąpił.")
else:
    raise AssertionError("Brak oczekiwanego wyjątku")
print("Wszystkie testy poprawne.")
```


**Wyjaśnienie:** Brak ocen nie jest średnią zero. Wyjątek informuje kod wywołujący o niemożności obliczenia wyniku.

**Sprawdź:** Średnie 4.0 i 5.0; wszystkie testy poprawne.


### Rozwiązanie zadania 9 — Lista zakupów z JSON


**Plik `magazyn.py`:**


```python-run
import json
from pathlib import Path

def wczytaj(sciezka):
    try:
        with open(sciezka, encoding="utf-8") as plik:
            dane = json.load(plik)
    except FileNotFoundError:
        return []
    if not isinstance(dane, list):
        raise ValueError("Oczekiwano listy.")
    for produkt in dane:
        if not isinstance(produkt, str):
            raise ValueError("Produkt powinien być tekstem.")
    return dane

def zapisz(sciezka, dane):
    sciezka = Path(sciezka)
    tmp = sciezka.with_name(sciezka.name + ".tmp")
    with open(tmp, "w", encoding="utf-8") as plik:
        json.dump(dane, plik, ensure_ascii=False, indent=2)
    tmp.replace(sciezka)
```


**Plik `main.py`:**


```python-run
from pathlib import Path
import magazyn

SCIEZKA = Path(__file__).resolve().parent / "zakupy.json"

def main():
    try:
        produkty = magazyn.wczytaj(SCIEZKA)
    except (OSError, ValueError) as blad:
        print(f"Błąd odczytu: {blad}")
        return
    produkt = input("Produkt: ").strip()
    if not produkt:
        print("Pusty produkt.")
        return
    produkty.append(produkt)
    try:
        magazyn.zapisz(SCIEZKA, produkty)
    except OSError as blad:
        print(f"Błąd zapisu: {blad}")
        return
    for element in produkty:
        print(element)

if __name__ == "__main__":
    main()
```


**Wyjaśnienie:** Rozdzielamy obsługę pliku i interakcję. Błąd wczytania zatrzymuje program przed zmianami, a dane są zapisywane przez plik tymczasowy.

**Sprawdź:** Po uruchomieniach z mleko i chleb plik zawiera oba produkty.


### Rozwiązanie zadania 10 — Kalkulator w trzech plikach


**Plik `dzialania.py`:**


```python-run
def dodaj(a, b):
    return a + b

def odejmij(a, b):
    return a - b
```


**Plik `main.py`:**


```python-run
import dzialania

def main():
    while True:
        wybor = input("Działanie (+, -, x): ").strip()
        if wybor == "x":
            break
        if wybor not in ("+", "-"):
            print("Nieznane działanie.")
            continue
        try:
            a = int(input("a: "))
            b = int(input("b: "))
        except ValueError:
            print("Podaj liczby całkowite.")
            continue
        if wybor == "+":
            wynik = dzialania.dodaj(a, b)
        else:
            wynik = dzialania.odejmij(a, b)
        print(f"Wynik: {wynik}")

if __name__ == "__main__":
    main()
```


**Plik `testy.py`:**


```python-run
from dzialania import dodaj, odejmij

assert dodaj(8, 2) == 10
assert dodaj(-8, 2) == -6
assert odejmij(8, 2) == 6
assert odejmij(0, 3) == -3
print("Testy kalkulatora poprawne.")
```


**Wyjaśnienie:** Pętla odpowiada za interakcję, a funkcje za działanie. `continue` wraca do menu bez obliczania błędnych danych. Testy korzystają z tego samego modułu co program.

**Sprawdź:** + oraz 8 i 2 → 10; - oraz 8 i 2 → 6. x kończy program.


### Rozwiązanie zadania dodatkowego


**Plik `oceny.py`:**


```python-run
def srednia(oceny):
    if not oceny:
        raise ValueError("Brak ocen")
    for ocena in oceny:
        if type(ocena) is not int or not 1 <= ocena <= 6:
            raise ValueError("Oceny muszą być całkowite od 1 do 6")
    return sum(oceny) / len(oceny)

def status(srednia_ocen):
    if srednia_ocen >= 3:
        return "zaliczono"
    return "do poprawy"
```


**Plik `main.py`:**


```python-run
from oceny import srednia, status

def main():
    oceny = []
    try:
        for i in range(1, 4):
            oceny.append(int(input(f"Ocena {i}: ")))
        wynik = srednia(oceny)
    except ValueError as blad:
        print(f"Niepoprawne dane: {blad}")
        return
    print(f"Średnia: {wynik:.2f}")
    print(status(wynik))

if __name__ == "__main__":
    main()
```


**Plik `testy.py`:**


```python-run
from oceny import srednia, status

assert srednia([2, 3, 4]) == 3
assert status(3) == "zaliczono"
assert status(2.9) == "do poprawy"
assert srednia([1, 6]) == 3.5
for dane in ([], [7], [2.5]):
    try:
        srednia(dane)
    except ValueError:
        pass
    else:
        raise AssertionError("Niepoprawne oceny nie zostały odrzucone")
print("Testy dziennika poprawne.")
```


**Wyjaśnienie:** `srednia()` sprawdza najpierw, czy lista jest niepusta, następnie każdą ocenę. `type(ocena) is not int` odrzuca wartości niebędące dokładnie liczbą całkowitą; w ten sposób odrzucamy także wartości logiczne. `status()` pracuje na obliczonej średniej, a `main()` odpowiada za komunikację z użytkownikiem. W `testy.py` instrukcja `pass` oznacza „nic nie rób” — oczekiwany wyjątek już potwierdził poprawne zachowanie.

---

## 17. Odpowiedzi — „Co wyświetli ten program?”

| Pytanie | Odpowiedź | Dlaczego? |
|---|---|---|
| 1 | `10` | Zaimportowano moduł, wywołano funkcję i wypisano zwróconą sumę. |
| 2 | `A`, `C`, `B` (kolejne wiersze) | A pochodzi z importu, C z pliku głównego, B z wywołania funkcji. |
| 3 | `10` (bez „Test”) | Importowany moduł ma inną wartość `__name__` niż `__main__`. |
| 4 | `NameError` | Nazwa modułu to `m`, a funkcję trzeba wywołać przez `m.wynik()`. |
| 5 | `Pierwszy`, potem `AssertionError` | Drugi warunek jest fałszywy; `Drugi` się nie wyświetli (w zwykłym trybie bez `-O`). |
| 6 | `Błąd`, `Koniec` (kolejne wiersze) | Funkcja zgłasza wyjątek, pasujący `except` go obsługuje, a program kontynuuje. |

## 18. Słowniczek najważniejszych pojęć

| Pojęcie | Znaczenie |
|---|---|
| Moduł | Jednostka kodu możliwa do importowania; tutaj plik `.py`. |
| Import | Udostępnianie modułu lub wybranych nazw w innym pliku. |
| Alias | Alternatywna nazwa nadana przez `as`. |
| Plik startowy | Skrypt, którego uruchomienie rozpoczyna pracę programu. |
| `__name__` | Specjalna nazwa identyfikująca moduł podczas wykonywania. |
| `__main__` | Nazwa nadawana modułowi będącemu punktem startowym programu. |
| Odpowiedzialność | Zadanie, które wykonuje dana część programu. |
| Zależność | Sytuacja, gdy jeden moduł potrzebuje kodu z innego. |
| Efekt uboczny | Działanie poza samym zwróceniem wyniku, np. zapis pliku. |
| Test | Sprawdzenie, czy kod zachowuje się zgodnie z oczekiwaniami. |
| `assert` | Sprawdzenie warunku w zwykłym trybie Pythona, wywołujące `AssertionError`, jeśli warunek jest fałszywy. |

## 19. Podsumowanie lekcji

Na początku poziomu II nie uczymy się nowego sposobu wykonywania działań matematycznych. Uczymy się organizować to, co już potrafimy napisać. Kod ma być zrozumiały, łatwy do poprawiania i możliwy do przetestowania.

Najważniejsze rzeczy do zapamiętania:

1. Jeden plik może udostępniać wiele funkcji innemu plikowi.
2. Import wykonuje kod najwyższego poziomu modułu podczas jego pierwszego normalnego wczytania.
3. `if __name__ == "__main__":` oddziela uruchomienie skryptu od importu.
4. Funkcje obliczeń i logiki powinny przyjmować dane oraz oddawać wynik, zamiast niepotrzebnie pytać użytkownika.
5. Plik główny steruje pracą, a moduły pomocnicze wykonują określone zadania.
6. Testy pozwalają sprawdzić funkcje bez całego menu.

### Czy możesz przejść do następnej lekcji?

Spróbuj bez notatek utworzyć moduł `przelicznik.py` z funkcją przeliczającą mile na kilometry (1 mila lądowa = 1.609344 km), `main.py` z jednym wywołaniem oraz `testy.py` sprawdzającym zero i jedną milę. Dla zera oczekuj 0, dla jednej mili 1.609344. Jeśli potrafisz wyjaśnić, dlaczego uruchomienie testów nie powoduje wyświetlenia menu, cel tej lekcji został osiągnięty.

## 20. Co dalej? — Python w praktyce — Poziom II — Lekcja 2 (12)

Proponowany następny temat: **programowanie obiektowe — klasy i obiekty, od podstaw**. Nauczymy się łączyć dane oraz związane z nimi funkcje w jeden element programu. Nie musisz znać klas, aby wykonać bieżącą lekcję.

---

*Materiał szkoleniowy — Python w praktyce, Poziom II, Lekcja 1 (11). Gotowe projekty i rozwiązania znajdują się w dołączonym archiwum ZIP.*

