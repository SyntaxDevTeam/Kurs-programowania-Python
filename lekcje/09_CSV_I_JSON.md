# Python od zera — Lekcja 9

**Poziom:** nauka od podstaw  
**Temat:** pliki CSV i JSON — przechowywanie uporządkowanych danych  
**Czas:** około 60–90 minut (podstawowy materiał i ćwiczenia; projekt oraz trudniejsze zadania mogą zająć dodatkowy czas)  
**Potrzebujesz:** Pythona 3 oraz edytora, np. Thonny lub Visual Studio Code.

> **Jak pracować z lekcją?** Czytaj rozdziały po kolei. Uruchom każdy program, obejrzyj utworzony plik i zmień wybrane dane. Zwróć uwagę na różnicę między informacją w pamięci programu a informacją zapisaną na dysku. Zadania rozwiązuj samodzielnie; przykładowe odpowiedzi znajdują się dopiero pod koniec. W paczce ZIP są gotowe pliki `.py`.

## Czego nauczysz się w tej lekcji?

Po zakończeniu lekcji będziesz umieć:

- wyjaśnić, do czego służą formaty **CSV** i **JSON**;
- odróżniać kolumnę, wiersz i nagłówek w pliku CSV;
- zapisywać i odczytywać CSV za pomocą modułu `csv`;
- używać `csv.reader()`, `csv.writer()`, `csv.DictReader()` i `csv.DictWriter()`;
- poprawnie wybrać separator kolumn i zrozumieć rolę `newline=""`;
- odczytywać liczby z CSV, pamiętając o zamianie tekstu na `int` lub `float`;
- rozpoznawać słowniki i listy zapisane w JSON;
- zapisywać i odczytywać JSON przez `json.dump()` i `json.load()`;
- poprawnie wyświetlać polskie znaki dzięki `encoding="utf-8"` i `ensure_ascii=False`;
- rozpoznawać brak pliku oraz błąd `json.JSONDecodeError`;
- zbudować **książkę kontaktów zapisującą dane w pliku `kontakty.json`**;
- rozwiązać 10 zadań i jedno zadanie dodatkowe.

---

## 1. Przypomnienie z poprzedniej lekcji

W lekcji 8 poznaliśmy zapisywanie tekstu do pliku:

```python
with open("wiadomosc.txt", "w", encoding="utf-8") as plik:
    plik.write("Cześć!\n")
```

Po uruchomieniu powstaje plik `wiadomosc.txt` z jednym wierszem `Cześć!`.

Uczyliśmy się też przechowywania kontaktów w słowniku:

```python
kontakty = {
    "Ola": "123456789",
    "Jan": "987654321"
}

print(kontakty["Ola"])
```

**Wynik:**

```text
123456789
```

Można zapisać dane po prostu jako linie tekstu, np. `Ola|123456789`. Ale gdy tych danych przybywa, samodzielne rozdzielanie i sprawdzanie wierszy staje się uciążliwe. Dziś poznamy gotowe formaty, które porządkują przechowywanie informacji.

**Ważne:** CSV i JSON to *formaty danych*, a nie nowe języki programowania. Python posiada moduły, które ułatwiają pracę z nimi.

---

## 2. Co to jest CSV? — zeszyt z tabelką

CSV to skrót od *Comma-Separated Values* — wartości oddzielone przecinkami. W praktyce spotkasz też inne separatory, zwłaszcza średniki (`;`).

Wyobraź sobie tabelę uczniów:

| imie | wiek | klasa |
|---|---:|---|
| Ola | 16 | 2A |
| Jan | 17 | 3B |
| Maja | 16 | 2A |

Tę samą tabelę można zapisać jako CSV z separatorem `;`:

```csv
imie;wiek;klasa
Ola;16;2A
Jan;17;3B
Maja;16;2A
```

- **Pierwszy wiersz** to nagłówek, czyli nazwy kolumn.
- **Każdy następny wiersz** opisuje jedną osobę.
- **Średnik** oddziela kolejne wartości.

W pliku o nazwie `uczniowie.csv` zawartość nadal jest tekstem. Dzięki ustalonej strukturze program potrafi jednak rozpoznać kolumny i wiersze.

### Czy przecinek jest obowiązkowy?

Nie. Spotkasz pliki rozdzielane przecinkiem, średnikiem i innymi znakami. **Program odczytujący musi użyć tego samego separatora, którego użyto przy zapisie.** W tej lekcji używamy przeważnie średnika, ponieważ jest czytelny również przy polskim zapisie liczb z przecinkiem.

### Dlaczego nie wystarczy `split(";")`?

Można nim rozdzielić prosty wiersz, ale prawdziwy CSV może zawierać separator wewnątrz wartości, np. opis `"mąka; cukier"`. Moduł `csv` potrafi prawidłowo obsłużyć wartości umieszczone w cudzysłowach.

---

## 3. Przygotowanie folderu do pracy

1. Utwórz folder `lekcja_09`.
2. Otwórz go w Thonny lub Visual Studio Code.
3. Utwórz plik `01_zapis_csv.py`.
4. Kolejne przykłady zapisuj w oddzielnych plikach `.py`.
5. Pliki `.csv` i `.json` tworzone przez programy możesz otwierać zwykłym edytorem tekstu.

**Uwaga:** nazwa pliku, np. `produkty.csv`, jest ścieżką względną. Taki plik zwykle trafia do **bieżącego folderu roboczego** programu, który może różnić się od folderu, w którym leży skrypt. Jeśli nie widzisz pliku, sprawdź ustawienia uruchamiania w edytorze.

---

## 4. Pierwszy CSV — `csv.writer()`

Najpierw musimy udostępnić moduł `csv`, a potem otworzyć plik do zapisu. Przepisz cały program:

```python
import csv

produkty = [
    ["produkt", "cena"],
    ["chleb", "5.50"],
    ["mleko", "4.20"],
    ["jabłka", "7.00"]
]

with open("produkty.csv", "w", newline="", encoding="utf-8") as plik:
    pisarz = csv.writer(plik, delimiter=";")
    pisarz.writerows(produkty)

print("Zapisano 3 produkty do produkty.csv")
```

**Wynik w konsoli:**

```text
Zapisano 3 produkty do produkty.csv
```

**Zawartość pliku `produkty.csv`:**

```csv
produkt;cena
chleb;5.50
mleko;4.20
jabłka;7.00
```

### Wyjaśnienie linijka po linijce

1. `import csv` pozwala korzystać z modułu do obsługi plików CSV.
2. `produkty` jest listą list. Pierwsza lista zawiera nagłówki, następne — dane.
3. `open("produkty.csv", "w", ...)` otwiera plik do zapisu. `"w"` **nadpisuje** dotychczasową zawartość.
4. `newline=""` oddaje obsługę końców wierszy modułowi `csv`. To zalecany sposób otwierania plików dla tego modułu.
5. `encoding="utf-8"` pozwala prawidłowo zapisywać polskie litery.
6. `csv.writer(plik, delimiter=";")` tworzy obiekt potrafiący zapisywać wiersze oddzielone średnikami.
7. `writerows(produkty)` zapisuje **wiele wierszy**. Dla jednego wiersza używamy `writerow(...)`.
8. Ostatni `print()` informuje użytkownika o zakończeniu pracy.

### Jedno `writerow()` i wiele `writerows()`

```python
pisarz.writerow(["Ola", 16])       # Jeden wiersz.
pisarz.writerows([["Jan", 17], ["Maja", 16]])  # Dwa wiersze.
```

Ten krótki fragment zakłada, że wcześniej utworzono `pisarz = csv.writer(...)`, jak w pełnym programie powyżej.

**Spróbuj:** dopisz produkt `ser` z ceną `9.90`, uruchom program i obejrzyj plik.

---

## 5. Odczyt CSV — `csv.reader()`

Skoro umiemy zapisywać tabelę, nauczmy się ją odczytywać. Poniższy program najpierw tworzy plik z danymi, a następnie czyta go, więc można uruchomić go od razu.

```python
import csv

# Samodzielnie przygotowujemy plik, aby przykład działał od razu.
with open("uczniowie.csv", "w", newline="", encoding="utf-8") as plik:
    pisarz = csv.writer(plik, delimiter=";")
    pisarz.writerows([
        ["imie", "wiek"],
        ["Ola", "16"],
        ["Jan", "17"]
    ])

with open("uczniowie.csv", "r", newline="", encoding="utf-8") as plik:
    czytnik = csv.reader(plik, delimiter=";")
    for wiersz in czytnik:
        print(wiersz)
```

**Wynik:**

```text
['imie', 'wiek']
['Ola', '16']
['Jan', '17']
```

### Dlaczego wartości są w nawiasach kwadratowych?

`csv.reader()` zwraca kolejne **wiersze jako listy**. W naszym przykładzie jeden wiersz jest listą dwóch elementów: imienia i wieku.

**Zauważ:** wiek `16` w odczytanym CSV ma postać tekstu `'16'`. Jeśli chcesz go dodać do liczby, użyj `int()`:

```python
wiek_tekst = "16"
wiek_liczba = int(wiek_tekst)

print(wiek_liczba + 1)
```

**Wynik:**

```text
17
```

### Co z pierwszym wierszem?

W tym przykładzie również nagłówek jest zwykłą listą. Jeśli nie chcemy wyświetlać nagłówka, możemy pominąć pierwszy wiersz:

```python
import csv

with open("uczniowie.csv", "r", newline="", encoding="utf-8") as plik:
    czytnik = csv.reader(plik, delimiter=";")
    next(czytnik, None)  # Pomiń nagłówek, jeśli istnieje.
    for wiersz in czytnik:
        print(wiersz)
```

`next(...)` pobiera kolejny element z czytnika. Dodatkowe `None` oznacza, że pusty plik nie spowoduje tutaj błędu `StopIteration`.

---

## 6. CSV ze słownikami — `DictWriter` i `DictReader`

Listy są przydatne, ale przy wielu kolumnach trzeba pamiętać, że np. `wiersz[0]` to imię, a `wiersz[1]` to ocena. **Słownik pozwala używać nazwy kolumny jako klucza.**

Oto kompletny program:

```python
import csv

uczniowie = [
    {"imie": "Ola", "ocena": 5},
    {"imie": "Jan", "ocena": 4}
]

with open("oceny.csv", "w", newline="", encoding="utf-8") as plik:
    kolumny = ["imie", "ocena"]
    pisarz = csv.DictWriter(plik, fieldnames=kolumny, delimiter=";")
    pisarz.writeheader()
    pisarz.writerows(uczniowie)

with open("oceny.csv", "r", newline="", encoding="utf-8") as plik:
    czytnik = csv.DictReader(plik, delimiter=";")
    for wiersz in czytnik:
        print(f'{wiersz["imie"]}: {wiersz["ocena"]}')
```

**Wynik:**

```text
Ola: 5
Jan: 4
```

### Najważniejsze elementy programu

- `csv.DictWriter(...)` zapisuje słowniki do tabeli CSV.
- `fieldnames=["imie", "ocena"]` określa kolejność i nazwy kolumn.
- `writeheader()` zapisuje wiersz nagłówka.
- `writerows(uczniowie)` zapisuje wszystkie słowniki z listy.
- `csv.DictReader(...)` odczytuje wiersz jako słownik, np. `{"imie": "Ola", "ocena": "5"}`.

Zwróć uwagę: po wczytaniu wartość `"5"` jest tekstem, mimo że podczas zapisu przekazaliśmy liczbę `5`.

### A co, gdy kolumny brakuje?

Jeśli nagłówek nie zawiera kolumny `ocena`, wyrażenie `wiersz["ocena"]` może spowodować `KeyError`. Dlatego nazwy kolumn w pliku i w kodzie muszą się zgadzać. Przy odczycie danych z nieznanych plików warto sprawdzać nagłówki przed dalszym przetwarzaniem.

---

## 7. Przeliczanie danych z CSV — średnia ocen

Spróbujmy zrobić coś użytecznego: obliczyć średnią ocen zapisanych w tabeli.

```python
import csv

with open("oceny_srednia.csv", "w", newline="", encoding="utf-8") as plik:
    pisarz = csv.writer(plik, delimiter=";")
    pisarz.writerows([
        ["imie", "ocena"],
        ["Ola", "5"],
        ["Jan", "4"],
        ["Maja", "3"]
    ])

suma = 0
liczba_ocen = 0

with open("oceny_srednia.csv", "r", newline="", encoding="utf-8") as plik:
    czytnik = csv.DictReader(plik, delimiter=";")
    for wiersz in czytnik:
        suma += int(wiersz["ocena"])
        liczba_ocen += 1

if liczba_ocen > 0:
    print(f"Średnia ocen: {suma / liczba_ocen:.2f}")
else:
    print("Brak ocen.")
```

**Wynik:**

```text
Średnia ocen: 4.00
```

### Jak program dochodzi do wyniku?

1. Tworzy plik z trzema ocenami: `5`, `4`, `3`.
2. Odczytuje każdy wiersz jako słownik.
3. Funkcja `int()` zmienia tekst na liczbę całkowitą.
4. `suma` zwiększa się po każdym wierszu: `5`, potem `9`, potem `12`.
5. `liczba_ocen` rośnie od `0` do `3`.
6. Program dzieli `12 / 3`, a zapis `:.2f` wyświetla dwa miejsca po przecinku.

**Dlaczego sprawdzamy `if liczba_ocen > 0`?** Żeby uniknąć dzielenia przez zero, jeżeli tabela nie zawiera ocen.

### Pułapka: niepoprawna liczba

```python
ocena = "pięć"
# int(ocena)  # Spowodowałoby ValueError.
```

Jeśli dane mają pochodzić od innych osób, zadbaj o ich sprawdzenie. W późniejszych lekcjach dokładniej zajmiemy się obsługą wyjątków.

---

## 8. Co to jest JSON? — uporządkowana notatka

CSV najlepiej pasuje do tabel, ale nie zawsze dane są tabelą. Pomyśl o jednej osobie, która ma imię, wiek, listę hobby oraz informację, czy jest uczniem.

Takie dane wygodnie zapisać w JSON (*JavaScript Object Notation*):

```json
{
  "imie": "Łucja",
  "wiek": 16,
  "uczen": true,
  "hobby": ["rysowanie", "muzyka"]
}
```

Dostrzegasz podobieństwo do słownika Pythona? JSON potrafi przechowywać między innymi **obiekty**, **tablice**, tekst, liczby oraz wartości logiczne.

### Podstawowe elementy JSON

| Element JSON | Znaczenie | Podobny element Pythona |
|---|---|---|
| `{ "imie": "Ola" }` | obiekt z kluczem i wartością | `dict` |
| `["pies", "kot"]` | tablica elementów | `list` |
| `16` | liczba | `int` |
| `3.5` | liczba dziesiętna | `float` |
| `true` / `false` | wartości logiczne | `True` / `False` |
| `null` | brak wartości | `None` |

**Ważne różnice:** w JSON nazwy kluczy zapisujemy w **podwójnych cudzysłowach**, a wartości logiczne to małe `true` i `false` (nie `True`, `False`). JSON nie dopuszcza przecinka po ostatniej pozycji w obiekcie lub tablicy.

### Jak wygląda bardziej złożony JSON?

```json
{
  "klasa": "2A",
  "uczniowie": [
    {"imie": "Ola", "punkty": 18},
    {"imie": "Jan", "punkty": 15}
  ]
}
```

To obiekt zawierający tekst oraz listę dwóch obiektów. W Pythonie możemy użyć zwykłego słownika i listy, a moduł `json` zajmie się prawidłowym zapisem.

---

## 9. Pierwszy zapis JSON — `json.dump()`

Przepisz program:

```python
import json

osoba = {
    "imie": "Łucja",
    "wiek": 16,
    "uczen": True,
    "hobby": ["rysowanie", "muzyka"]
}

with open("osoba.json", "w", encoding="utf-8") as plik:
    json.dump(osoba, plik, ensure_ascii=False, indent=2)

print("Zapisano osoba.json")
```

**Wynik w konsoli:**

```text
Zapisano osoba.json
```

**Zawartość pliku `osoba.json`:**

```json
{
  "imie": "Łucja",
  "wiek": 16,
  "uczen": true,
  "hobby": [
    "rysowanie",
    "muzyka"
  ]
}
```

### Wyjaśnienie

1. `import json` pozwala korzystać z modułu JSON.
2. `osoba` jest zwykłym słownikiem Pythona.
3. `open(..., "w", encoding="utf-8")` otwiera plik do zapisu.
4. `json.dump(osoba, plik, ...)` zamienia dane Pythona na JSON i zapisuje je do wskazanego pliku.
5. `ensure_ascii=False` sprawia, że polskie litery są zapisane w czytelnej postaci zamiast sekwencji `\u....`.
6. `indent=2` dodaje wcięcia, dzięki którym plik łatwiej przeczytać.

**Zapamiętaj:** `json.dump()` zapisuje dane do pliku, ale `json.dumps()` zwraca tekst JSON do zmiennej. Podobnie `json.load()` czyta z pliku, a `json.loads()` odczytuje tekst JSON przechowywany w zmiennej.

```python
import json

tekst = json.dumps({"punkty": 5}, indent=2)
print(tekst)
```

**Wynik:**

```json
{
  "punkty": 5
}
```

---

## 10. Odczyt JSON — `json.load()`

Poniższy przykład przygotowuje plik `pogoda.json`, odczytuje go i używa wartości jak zwykłego słownika.

```python
import json

dane = {
    "miasto": "Kraków",
    "temperatura": 19,
    "pada": False
}

with open("pogoda.json", "w", encoding="utf-8") as plik:
    json.dump(dane, plik, ensure_ascii=False, indent=2)

with open("pogoda.json", "r", encoding="utf-8") as plik:
    odczytane = json.load(plik)

print(odczytane["miasto"])
print(odczytane["temperatura"] + 1)
```

**Wynik:**

```text
Kraków
20
```

Dlaczego `20`? Plik JSON zawiera liczbę `19`, a nie tekst `"19"`. Po odczycie `json.load()` zachowuje typ liczbowy, więc możemy od razu dodać `1`.

### CSV i JSON inaczej traktują liczby

- W odczytanym **CSV** wartości pól są tekstem. Do obliczeń zazwyczaj potrzebne jest `int()` lub `float()`.
- W odczytanym **JSON** liczby są odczytywane jako liczby, o ile zapisano je w JSON jako liczby, bez cudzysłowów.

```python
import json

print(type(json.loads('16')))
print(type(json.loads('"16"')))
```

**Wynik:**

```text
<class 'int'>
<class 'str'>
```

### Czy `json.load()` zawsze zwraca słownik?

Nie. Plik JSON może zawierać słownik, listę, liczbę lub inny poprawny typ JSON. Jeśli nasz program zakłada, że w pliku ma być słownik, powinien to sprawdzić, zanim zacznie korzystać z kluczy.

---

## 11. Brak pliku i niepoprawny JSON

W lekcji 8 poznaliśmy `FileNotFoundError`. Przy JSON może pojawić się drugi ważny błąd: `json.JSONDecodeError`, gdy zawartość nie jest poprawnym JSON-em.

Poniższy program specjalnie tworzy błędny plik, aby pokazać, jak go rozpoznać:

```python
import json

# Symulujemy niepoprawny plik do nauki obsługi błędów.
with open("bledny.json", "w", encoding="utf-8") as plik:
    plik.write('{"imie": "Ola",}')

try:
    with open("bledny.json", "r", encoding="utf-8") as plik:
        dane = json.load(plik)
    print(dane)
except FileNotFoundError:
    print("Plik nie istnieje.")
except json.JSONDecodeError:
    print("Plik ma niepoprawny format JSON.")
```

**Wynik:**

```text
Plik ma niepoprawny format JSON.
```

Problemem jest przecinek po ostatnim elemencie:

```json
{"imie": "Ola",}
```

Poprawna wersja:

```json
{"imie": "Ola"}
```

### Dlaczego nie wolno po prostu nadpisywać błędnego pliku?

Wyobraź sobie, że użytkownik ma w `kontakty.json` kilkadziesiąt ważnych numerów. Jeśli program zobaczy błąd, ustawi pusty słownik i natychmiast zapisze go przez tryb `"w"`, może **utracić wszystkie dotychczasowe dane**.

Lepsza zasada: **przerwij zapis i pokaż zrozumiały komunikat**, dopóki plik nie zostanie naprawiony. Tak właśnie postąpimy w głównym projekcie.

---

## 12. CSV czy JSON? Kiedy używać którego formatu?

| Sytuacja | Wygodniejszy format | Dlaczego? |
|---|---|---|
| Tabela ocen z wierszami i kolumnami | CSV | Prosty układ tabelaryczny |
| Eksport danych do arkusza kalkulacyjnego | CSV | Wiele arkuszy obsługuje CSV |
| Ustawienia programu | JSON | Można zapisać różne typy wartości |
| Lista uczniów z dodatkowymi szczegółami | JSON | Można zagnieżdżać listy i słowniki |
| Prosty raport sprzedaży | CSV | Łatwo przeglądać kolejne wiersze |
| Książka kontaktów zapisana jako słownik | JSON | Naturalny zapis klucz → wartość |

**Nie ma formatu „zawsze lepszego”.** Wybór zależy od rodzaju danych i sposobu ich używania.

**Dodatkowa uwaga:** JSON i CSV to formaty tekstowe, a nie bazy danych. Dobrze nadają się do niewielkich szkolnych projektów, lecz nie zastępują systemu bazodanowego w rozbudowanych aplikacjach.

---

## 13. Projekt główny — książka kontaktów zapisana w JSON

W lekcji 7 kontakty były w słowniku, a w lekcji 8 zapisywaliśmy je jako własny format tekstowy. Teraz użyjemy standardowego formatu JSON.

### Co program powinien umieć?

1. Wczytać zapisane kontakty przy uruchomieniu.
2. Dodawać lub zmieniać numery telefonów.
3. Znajdować kontakt po imieniu.
4. Wyświetlać wszystkie kontakty w kolejności alfabetycznej.
5. Usuwać wybrane kontakty.
6. Zapisywać zmiany do `kontakty.json`.
7. Nie nadpisywać uszkodzonego pliku danymi pustymi.

### Krok A — wczytanie danych

```python
import json

PLIK = "kontakty.json"

def wczytaj_kontakty():
    try:
        with open(PLIK, "r", encoding="utf-8") as plik:
            kontakty = json.load(plik)
    except FileNotFoundError:
        return {}  # Przy pierwszym uruchomieniu nie ma jeszcze pliku.
    except json.JSONDecodeError:
        raise ValueError("Plik kontaktów jest uszkodzony.")

    if not isinstance(kontakty, dict):
        raise ValueError("Dane powinny być słownikiem.")

    return kontakty
```

- Funkcja `wczytaj_kontakty()` otwiera plik i zwraca słownik.
- Przy pierwszym uruchomieniu `FileNotFoundError` oznacza, że można rozpocząć z pustą książką kontaktów.
- `json.JSONDecodeError` sygnalizuje błędny plik. Nie udajemy, że plik jest pusty.
- `raise ValueError(...)` zgłasza błąd, który program główny może przechwycić i bezpiecznie zakończyć pracę.
- `isinstance(kontakty, dict)` sprawdza, czy odczytany obiekt jest słownikiem.

To dwa nowe przydatne elementy (`raise`, `isinstance`). W tym projekcie wystarczy rozumieć ich zadanie; szczegółowo omówimy obsługę błędów w następnej lekcji.

### Krok B — zapis danych

```python
def zapisz_kontakty(kontakty):
    with open(PLIK, "w", encoding="utf-8") as plik:
        json.dump(kontakty, plik, ensure_ascii=False, indent=2)
```

Zwróć uwagę, że **po każdym dodaniu lub usunięciu kontaktu** program wywoła zapis. Dzięki temu nie trzeba pamiętać o zapisywaniu danych dopiero przy zamykaniu programu.

### Krok C — kompletny program

Poniższy kod zapisz w pliku `08_ksiazka_kontaktow_json.py`. Nie musisz od razu pamiętać każdej linijki. Najpierw przeczytaj opisy funkcji, a potem uruchom program i przetestuj menu.

```python
import json

PLIK = "kontakty.json"

def wczytaj_kontakty():
    try:
        with open(PLIK, "r", encoding="utf-8") as plik:
            kontakty = json.load(plik)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        raise ValueError("Plik kontaktów jest uszkodzony.")

    if not isinstance(kontakty, dict):
        raise ValueError("Plik kontaktów powinien zawierać słownik.")

    for imie, telefon in kontakty.items():
        if not isinstance(imie, str) or not isinstance(telefon, str):
            raise ValueError("Nazwy i telefony muszą być tekstem.")

    return kontakty

def zapisz_kontakty(kontakty):
    with open(PLIK, "w", encoding="utf-8") as plik:
        json.dump(kontakty, plik, ensure_ascii=False, indent=2)

def pokaz_kontakty(kontakty):
    if not kontakty:
        print("Brak kontaktów.")
        return

    for imie in sorted(kontakty):
        print(f"{imie}: {kontakty[imie]}")

def main():
    try:
        kontakty = wczytaj_kontakty()
    except (ValueError, OSError) as blad:
        print(f"Nie można wczytać kontaktów: {blad}")
        print("Dane nie zostaną nadpisane.")
        return

    while True:
        print("\n=== KSIĄŻKA KONTAKTÓW ===")
        print("1. Dodaj lub zmień kontakt")
        print("2. Znajdź kontakt")
        print("3. Pokaż wszystkie kontakty")
        print("4. Usuń kontakt")
        print("5. Zakończ")
        wybor = input("Wybierz opcję: ").strip()

        if wybor == "1":
            imie = input("Imię: ").strip()
            telefon = input("Telefon: ").strip()
            if not imie or not telefon:
                print("Imię i telefon nie mogą być puste.")
                continue
            nowe = kontakty.copy()
            nowe[imie] = telefon
            try:
                zapisz_kontakty(nowe)
            except OSError as blad:
                print(f"Nie udało się zapisać: {blad}")
            else:
                kontakty = nowe
                print("Kontakt zapisany.")

        elif wybor == "2":
            imie = input("Kogo szukasz? ").strip()
            print(kontakty.get(imie, "Nie znaleziono kontaktu."))

        elif wybor == "3":
            pokaz_kontakty(kontakty)

        elif wybor == "4":
            imie = input("Kogo usunąć? ").strip()
            if imie not in kontakty:
                print("Nie ma takiego kontaktu.")
                continue
            nowe = kontakty.copy()
            del nowe[imie]
            try:
                zapisz_kontakty(nowe)
            except OSError as blad:
                print(f"Nie udało się zapisać: {blad}")
            else:
                kontakty = nowe
                print("Kontakt usunięty.")

        elif wybor == "5":
            print("Do zobaczenia!")
            break

        else:
            print("Nieznana opcja.")

main()
```

### Jeszcze dwie nowe konstrukcje w projekcie

W pełnym programie po `try` i `except` pojawia się również `else:`. W tym miejscu oznacza ono: **wykonaj ten blok tylko wtedy, gdy w `try` nie wystąpił przechwycony błąd**. Dzięki temu komunikat „Kontakt zapisany” pojawia się dopiero po udanym zapisie.

Widzisz też instrukcję `raise ValueError(...)`. Oznacza ona: **zgłoś błąd**, jeśli plik zawiera niewłaściwe dane. Wcześniej nasz program główny przechwytuje taki błąd, pokazuje komunikat i kończy działanie bez nadpisywania pliku. To wprowadzenie do zagadnień, które dokładniej poznamy w lekcji 10.

Moduły `csv` i `json` należą do standardowej biblioteki Pythona: **nie trzeba ich osobno instalować**.

### Przykładowe użycie

```text
=== KSIĄŻKA KONTAKTÓW ===
1. Dodaj lub zmień kontakt
2. Znajdź kontakt
3. Pokaż wszystkie kontakty
4. Usuń kontakt
5. Zakończ
Wybierz opcję: 1
Imię: Ola
Telefon: 123456789
Kontakt zapisany.
```

Po zapisaniu zawartość `kontakty.json` może wyglądać tak:

```json
{
  "Ola": "123456789"
}
```

### Cztery testy do wykonania

1. **Zapis i odczyt:** dodaj kontakt, zamknij program, uruchom ponownie i sprawdź listę.
2. **Zmiana numeru:** dodaj ponownie to samo imię z innym numerem, a następnie odczytaj kontakt.
3. **Usuwanie:** usuń wybrany kontakt, zamknij i ponownie uruchom program.
4. **Błędne dane:** przy wyłączonym programie wpisz do `kontakty.json` niepoprawną zawartość, np. `{zły zapis}`. Program powinien zgłosić błąd i **nie zapisać pustego słownika**. Przed takim testem wykonaj kopię pliku z prawdziwymi kontaktami.

### Co oznacza `nowe = kontakty.copy()`?

Tworzymy kopię słownika, zmieniamy ją i próbujemy zapisać. Dopiero gdy zapis się powiedzie, zastępujemy słownik w pamięci tą nową wersją. W ten sposób błąd zapisu nie powoduje natychmiastowej zmiany danych wyświetlanych w programie. To wciąż prosty projekt szkolny — nie gwarantuje ochrony przed awarią komputera w środku zapisywania.

---

## 14. Mini-projekt — lista produktów w CSV

Zastosujmy CSV do innego zadania. Załóżmy, że chcemy zapisać zakupy do tabeli.

```python
import csv

produkty = [
    {"produkt": "chleb", "ilosc": 2},
    {"produkt": "mleko", "ilosc": 1},
    {"produkt": "jabłka", "ilosc": 5}
]

with open("lista_produktow.csv", "w", newline="", encoding="utf-8") as plik:
    pisarz = csv.DictWriter(plik, fieldnames=["produkt", "ilosc"], delimiter=";")
    pisarz.writeheader()
    pisarz.writerows(produkty)

print("Zapisano listę zakupów.")
```

**Plik `lista_produktow.csv`:**

```csv
produkt;ilosc
chleb;2
mleko;1
jabłka;5
```

**Spróbuj samodzielnie:** zmień program tak, aby zapisywał również cenę jednego produktu. Dodaj kolumnę `cena` i sprawdź nową tabelę.

---

## 15. Typowe błędy początkujących

### Błąd 1 — inny separator przy zapisie i odczycie

Jeśli plik zapisano z `delimiter=";"`, ale odczytasz go z domyślnym przecinkiem, Python może potraktować cały wiersz jako jedną kolumnę.

### Błąd 2 — brak `newline=""` przy CSV

Na niektórych systemach nieprawidłowe otwieranie pliku CSV może prowadzić do dodatkowych pustych wierszy. Przy module `csv` używaj `newline=""`.

### Błąd 3 — próba dodawania tekstu i liczby

```python
cena = "5.50"
# print(cena + 2)  # TypeError

print(float(cena) + 2)
```

**Wynik:**

```text
7.5
```

### Błąd 4 — mylenie `True` z `true`

W kodzie Pythona wpisujemy `True`. W pliku JSON zapisuje się `true`. Moduł `json` wykonuje tę zmianę automatycznie.

### Błąd 5 — zbędny przecinek na końcu JSON

```json
{"imie": "Ola",}
```

Tak zapisany JSON jest niepoprawny. W Pythonie przecinki końcowe w pewnych strukturach są dozwolone, ale **JSON ich nie dopuszcza**.

### Błąd 6 — używanie `json.dump()` jak `json.load()`

- `dump()` — *zapisuje* do pliku.
- `load()` — *czyta* z pliku.

### Błąd 7 — przypadkowe nadpisanie pliku

Tryb `"w"` zastępuje istniejącą zawartość. Nie używaj go do ważnych danych bez sprawdzenia, co program ma zapisać.

### Błąd 8 — niezabezpieczony odczyt błędnego pliku

Jeśli `json.load()` nie może odczytać danych, pokaż błąd. **Nie usuwaj automatycznie danych użytkownika.**

---

## 16. Dobre nawyki podczas pracy z CSV i JSON

- Otwieraj pliki tekstowe z `encoding="utf-8"`.
- Przy module `csv` dodawaj `newline=""`.
- Sprawdzaj, jaki separator ma rzeczywisty plik CSV.
- Używaj `DictReader` i `DictWriter`, gdy nazwy kolumn są ważne.
- Pamiętaj, że odczyt CSV zwraca tekst; zamieniaj wartości na liczby przed obliczeniami.
- Przy JSON korzystaj z `indent=2` i `ensure_ascii=False`, gdy zależy Ci na czytelności.
- Sprawdzaj typ danych po `json.load()`, jeśli dalszy kod oczekuje konkretnej struktury.
- Wykonuj kopię ważnych plików przed eksperymentami z kodem.
- Nie zmieniaj ręcznie plików z prawdziwymi danymi bez zapasowej kopii.

---

## 17. Sprawdź, czy rozumiesz pojęcia

Spróbuj odpowiedzieć własnymi słowami:

1. Co oznacza nagłówek w CSV?
2. Dlaczego plik `produkty.csv` otwieramy z `newline=""`?
3. Kiedy wygodniejszy jest `DictReader` niż zwykły `reader`?
4. Czy wiek odczytany z CSV jest od razu liczbą?
5. Co robi `json.dump()` i co robi `json.load()`?
6. Dlaczego w JSON występuje `true`, a w Pythonie `True`?
7. Co oznacza `json.JSONDecodeError`?
8. Dlaczego uszkodzonego pliku kontaktów nie powinno się nadpisywać pustym słownikiem?
9. Jaką korzyść daje `indent=2`?
10. Kiedy wybrałbyś CSV, a kiedy JSON?

---

## 18. Zadania do samodzielnego wykonania

**Zasada:** zanim zajrzysz do rozwiązań, spróbuj wykonać zadanie samodzielnie. Każde zadanie zapisz w osobnym pliku `.py`. Używaj tylko elementów poznanych w lekcjach 1–9.

### Zadanie 1 — Owoce w tabeli

Utwórz `ulubione_owoce.csv` z kolumnami `owoc` oraz `kolor`. Zapisz w nim trzy owoce, korzystając z `csv.writer()` i separatora `;`.

**Przykładowe dane:** jabłko — czerwony, banan — żółty, kiwi — zielony.

**Podpowiedź:** `writerow()` zapisuje jeden wiersz.

### Zadanie 2 — Czytamy tabelę owoców

Odczytaj plik `owoce.csv` z kolumnami `owoc` i `kolor`. Dla każdego wiersza wyświetl napis `jabłko — czerwony`. Jeśli nie masz pliku, utwórz go wcześniej w programie.

**Podpowiedź:** użyj `csv.DictReader()`.

### Zadanie 3 — Suma zakupów

W pliku CSV przechowuj kolumny `produkt` i `cena`. Dla trzech przykładowych produktów oblicz sumę wszystkich cen.

**Oczekiwany wynik dla cen 5.50, 4.20 i 8.30:**

```text
Razem: 18.00 zł
```

**Podpowiedź:** użyj `float()` podczas odczytu.

### Zadanie 4 — Kto ma wysoką ocenę?

Zapisz w CSV trzy osoby z ocenami `5`, `4`, `6`. Następnie wyświetl imiona osób, które uzyskały ocenę **co najmniej 5**.

**Oczekiwany wynik dla Oli (5), Jana (4) i Mai (6):**

```text
Ola
Maja
```

**Podpowiedź:** połącz `DictReader`, `int()` i `if`.

### Zadanie 5 — Moja książka

Utwórz plik `ksiazka.json` zawierający tytuł książki, liczbę stron i informację, czy została przeczytana.

**Przykład:** `"Mały Książę"`, `96`, `True`.

**Podpowiedź:** skorzystaj z `json.dump()`.

### Zadanie 6 — Odczyt informacji o zwierzęciu

Zapisz w JSON gatunek, imię i wiek zwierzęcia. Wczytaj plik i wyświetl zdanie w rodzaju:

```text
Puszek ma 3 lata.
```

**Podpowiedź:** po `json.load()` użyj kluczy słownika.

### Zadanie 7 — Ranking wyników

Zapisz do JSON listę trzech słowników, w których są `imie` i `punkty`. Odczytaj ją i znajdź osobę z największą liczbą punktów.

**Dane:** Ola — 16 pkt, Jan — 11 pkt, Maja — 19 pkt.

**Oczekiwany wynik:**

```text
Najlepszy wynik: Maja (19 pkt)
```

**Podpowiedź:** użyj pętli `for` i porównaj wartości `punkty`.

### Zadanie 8 — Ustawienia programu

Utwórz `ustawienia.json` z polami `glosnosc` i `muzyka`. Odczytaj plik, zmień głośność z `60` na `40`, a następnie zapisz zmodyfikowane dane do tego samego pliku.

**Podpowiedź:** po odczycie zmień wartość w słowniku, a potem użyj `json.dump()`.

### Zadanie 9 — Niepoprawny plik JSON

Przygotuj plik `dane_zad9.json` z błędną zawartością. Napisz program, który wykrywa, że JSON jest niepoprawny, i wyświetla zrozumiały komunikat zamiast przerywać działanie z nieczytelnym błędem.

**Podpowiedź:** obsłuż `json.JSONDecodeError`.

### Zadanie 10 — Przenoszenie danych z CSV do JSON

Utwórz `kontakty_csv.csv` zawierający kolumny `imie` i `telefon`. Odczytaj dane, zbuduj słownik, a następnie zapisz go w `kontakty_z_csv.json`.

**Przykładowy wynik:**

```text
Przeniesiono 2 kontakty.
```

**Podpowiedź:** połącz `csv.DictReader()` i `json.dump()`.

### Zadanie dodatkowe — Trwała lista zakupów w JSON

Napisz program, który wczytuje `zakupy.json` jako listę, pobiera nazwę kolejnego produktu i zapisuje zaktualizowaną listę. Gdy plik nie istnieje, program powinien zacząć od pustej listy. Gdy jest uszkodzony, **nie może go nadpisać**.

**Podpowiedź:** wykorzystaj `FileNotFoundError`, `json.JSONDecodeError` oraz `append()`.

---

## 19. Co wyświetli ten program? — sprawdź rozumienie

Nie uruchamiaj od razu kodu! Najpierw spróbuj przewidzieć wynik, a potem sprawdź odpowiedzi w rozdziale 21.

### Pytanie 1

```python
import json

dane = json.loads('{"wiek": 16}')
print(dane["wiek"] + 2)
```

### Pytanie 2

```python
import json

dane = json.loads('{"aktywny": true}')
print(dane["aktywny"])
```

### Pytanie 3

```python
import csv

tekst = "Ola;5;2A"
print(tekst.split(";"))
```

### Pytanie 4

```python
import json

lista = json.loads('["kot", "pies", "koń"]')
print(len(lista))
```

### Pytanie 5

```python
import json

dane = {"punkty": 4}
napis = json.dumps(dane)
print(type(napis).__name__)
```

### Pytanie 6

```python
import json

ustawienia = json.loads('{"muzyka": false}')
if ustawienia["muzyka"]:
    print("Muzyka włączona")
else:
    print("Muzyka wyłączona")
```

---

## 20. Rozwiązania zadań — zajrzyj po samodzielnej próbie

Poniżej znajdują się kompletne rozwiązania. W ZIP są również oddzielne pliki `.py` odpowiadające zadaniom. **Nie trzeba przepisywać kodu dokładnie tak samo:** jedno zadanie można rozwiązać na kilka poprawnych sposobów.

### Rozwiązanie 1 — Owoce w tabeli

```python
import csv

with open("ulubione_owoce.csv", "w", newline="", encoding="utf-8") as plik:
    pisarz = csv.writer(plik, delimiter=";")
    pisarz.writerow(["owoc", "kolor"])
    pisarz.writerow(["jabłko", "czerwony"])
    pisarz.writerow(["banan", "żółty"])
    pisarz.writerow(["kiwi", "zielony"])

print("Zapisano 3 owoce.")
```

**Dlaczego to działa?** Pierwsza linia jest nagłówkiem, a pozostałe opisują owoce. Separator `;` musi być taki sam podczas odczytu.

### Rozwiązanie 2 — Czytamy tabelę owoców

```python
import csv

with open("owoce.csv", "w", newline="", encoding="utf-8") as plik:
    csv.writer(plik, delimiter=";").writerows([
        ["owoc", "kolor"],
        ["jabłko", "czerwony"],
        ["banan", "żółty"]
    ])

with open("owoce.csv", "r", newline="", encoding="utf-8") as plik:
    czytnik = csv.DictReader(plik, delimiter=";")
    for wiersz in czytnik:
        print(f'{wiersz["owoc"]} — {wiersz["kolor"]}')
```

**Dlaczego to działa?** `DictReader` zamienia każdy wiersz na słownik. Klucze `owoc` i `kolor` pochodzą z nagłówka pliku.

### Rozwiązanie 3 — Suma zakupów

```python
import csv

with open("ceny.csv", "w", newline="", encoding="utf-8") as plik:
    csv.writer(plik, delimiter=";").writerows([
        ["produkt", "cena"],
        ["chleb", "5.50"],
        ["mleko", "4.20"],
        ["masło", "8.30"]
    ])

suma = 0.0
with open("ceny.csv", "r", newline="", encoding="utf-8") as plik:
    for wiersz in csv.DictReader(plik, delimiter=";"):
        suma += float(wiersz["cena"])

print(f"Razem: {suma:.2f} zł")
```

**Dlaczego to działa?** `float()` zamienia tekstowe ceny odczytane z CSV na liczby; dopiero po zamianie można je dodawać.

### Rozwiązanie 4 — Kto ma wysoką ocenę?

```python
import csv

with open("klasa.csv", "w", newline="", encoding="utf-8") as plik:
    pisarz = csv.DictWriter(plik, fieldnames=["imie", "ocena"], delimiter=";")
    pisarz.writeheader()
    pisarz.writerows([
        {"imie": "Ola", "ocena": 5},
        {"imie": "Jan", "ocena": 4},
        {"imie": "Maja", "ocena": 6}
    ])

with open("klasa.csv", "r", newline="", encoding="utf-8") as plik:
    for wiersz in csv.DictReader(plik, delimiter=";"):
        if int(wiersz["ocena"]) >= 5:
            print(wiersz["imie"])
```

**Dlaczego to działa?** Warunek `>= 5` sprawdza, czy ocena jest większa lub równa pięć. `int()` jest potrzebne, ponieważ wartości w CSV są tekstem.

### Rozwiązanie 5 — Moja książka

```python
import json

ksiazka = {"tytul": "Mały Książę", "strony": 96, "przeczytana": True}

with open("ksiazka.json", "w", encoding="utf-8") as plik:
    json.dump(ksiazka, plik, ensure_ascii=False, indent=2)

print("Zapisano książkę.")
```

**Dlaczego to działa?** `json.dump()` sam zapisuje wartości Pythona w poprawnym formacie JSON. Dla `True` zapisze `true`.

### Rozwiązanie 6 — Odczyt informacji o zwierzęciu

```python
import json

with open("zwierze.json", "w", encoding="utf-8") as plik:
    json.dump({"gatunek": "kot", "imie": "Puszek", "wiek": 3}, plik, ensure_ascii=False)

with open("zwierze.json", "r", encoding="utf-8") as plik:
    zwierze = json.load(plik)

print(f'{zwierze["imie"]} ma {zwierze["wiek"]} lata.')
```

**Dlaczego to działa?** `json.load()` odtwarza słownik i zachowuje liczbę jako liczbę. Wartości pobieramy kluczami.

### Rozwiązanie 7 — Ranking wyników

```python
import json

wyniki = [
    {"imie": "Ola", "punkty": 16},
    {"imie": "Jan", "punkty": 11},
    {"imie": "Maja", "punkty": 19}
]

with open("wyniki.json", "w", encoding="utf-8") as plik:
    json.dump(wyniki, plik, ensure_ascii=False, indent=2)

with open("wyniki.json", "r", encoding="utf-8") as plik:
    wczytane = json.load(plik)

najlepszy = wczytane[0]
for osoba in wczytane:
    if osoba["punkty"] > najlepszy["punkty"]:
        najlepszy = osoba
print(f'Najlepszy wynik: {najlepszy["imie"]} ({najlepszy["punkty"]} pkt)')
```

**Dlaczego to działa?** Zwykła pętla porównuje wynik każdej osoby z najlepszym dotychczasowym wynikiem. Nie jest potrzebna żadna dodatkowa biblioteka.

### Rozwiązanie 8 — Ustawienia programu

```python
import json

with open("ustawienia.json", "w", encoding="utf-8") as plik:
    json.dump({"glosnosc": 60, "muzyka": True}, plik)

with open("ustawienia.json", "r", encoding="utf-8") as plik:
    ustawienia = json.load(plik)

ustawienia["glosnosc"] = 40

with open("ustawienia.json", "w", encoding="utf-8") as plik:
    json.dump(ustawienia, plik, indent=2)

print("Zmieniono głośność na 40.")
```

**Dlaczego to działa?** Program najpierw odczytuje ustawienia, następnie zmienia tylko jedno pole i zapisuje cały poprawiony słownik.

### Rozwiązanie 9 — Niepoprawny plik JSON

```python
import json

with open("dane_zad9.json", "w", encoding="utf-8") as plik:
    plik.write("{niepoprawny JSON}")

try:
    with open("dane_zad9.json", "r", encoding="utf-8") as plik:
        dane = json.load(plik)
    print(dane)
except FileNotFoundError:
    print("Nie znaleziono pliku.")
except json.JSONDecodeError:
    print("Nie udało się odczytać danych JSON.")
```

**Dlaczego to działa?** Błędny JSON wywołuje `json.JSONDecodeError`. Jego przechwycenie pozwala wyświetlić własny komunikat.

### Rozwiązanie 10 — Przenoszenie danych z CSV do JSON

```python
import csv
import json

with open("kontakty_csv.csv", "w", newline="", encoding="utf-8") as plik:
    pisarz = csv.DictWriter(plik, fieldnames=["imie", "telefon"], delimiter=";")
    pisarz.writeheader()
    pisarz.writerows([
        {"imie": "Ola", "telefon": "123456789"},
        {"imie": "Jan", "telefon": "987654321"}
    ])

kontakty = {}
with open("kontakty_csv.csv", "r", newline="", encoding="utf-8") as plik:
    for wiersz in csv.DictReader(plik, delimiter=";"):
        kontakty[wiersz["imie"]] = wiersz["telefon"]

with open("kontakty_z_csv.json", "w", encoding="utf-8") as plik:
    json.dump(kontakty, plik, ensure_ascii=False, indent=2)

print(f"Przeniesiono {len(kontakty)} kontakty.")
```

**Dlaczego to działa?** Każdy wiersz CSV staje się wpisem w słowniku, a gotowy słownik zapisujemy przez `json.dump()`.

### Rozwiązanie zadania dodatkowego — Trwała lista zakupów w JSON

```python
import json

plik_nazwa = "zakupy.json"
try:
    with open(plik_nazwa, "r", encoding="utf-8") as plik:
        zakupy = json.load(plik)
except FileNotFoundError:
    zakupy = []
except json.JSONDecodeError:
    zakupy = None
    print("Plik jest uszkodzony; nie zapisuję zmian.")
else:
    if not isinstance(zakupy, list):
        print("Plik powinien zawierać listę; nie zapisuję zmian.")
        zakupy = None

if zakupy is not None:
    nowa_rzecz = input("Co dodać? ").strip()
    if nowa_rzecz:
        zakupy.append(nowa_rzecz)
        with open(plik_nazwa, "w", encoding="utf-8") as plik:
            json.dump(zakupy, plik, ensure_ascii=False, indent=2)
        print(f"Lista zakupów: {', '.join(zakupy)}")
    else:
        print("Nie dodano pustej nazwy.")
```

**Dlaczego to działa?** Brak pliku oznacza nową listę. Uszkodzony JSON nie jest usuwany ani nadpisywany. Gdy plik zawiera poprawne dane, można do listy dopisać kolejny produkt.

---

## 21. Odpowiedzi — „Co wyświetli ten program?”

**Pytanie 1:**

```text
18
```

`json.loads()` odczytał wartość `16` jako liczbę, więc dodanie `2` daje `18`.

**Pytanie 2:**

```text
True
```

W JSON zapisujemy `true`, ale po odczycie w Pythonie otrzymujemy `True`.

**Pytanie 3:**

```text
['Ola', '5', '2A']
```

`split(";")` dzieli zwykły tekst po średniku i tworzy listę napisów.

**Pytanie 4:**

```text
3
```

Lista zawiera trzy elementy.

**Pytanie 5:**

```text
str
```

`json.dumps()` zwraca tekst, czyli wartość typu `str`.

**Pytanie 6:**

```text
Muzyka wyłączona
```

W JSON zapisano `false`, które Python po odczycie interpretuje jako `False`. Dlatego wykonuje się gałąź `else`.

---

## 22. Podsumowanie lekcji

Najważniejsze umiejętności:

| Polecenie lub pojęcie | Do czego służy? |
|---|---|
| `import csv` | Udostępnia narzędzia do plików CSV |
| `csv.writer()` | Zapisuje wiersze CSV |
| `csv.reader()` | Odczytuje wiersze CSV jako listy |
| `csv.DictWriter()` | Zapisuje wiersze ze słowników |
| `csv.DictReader()` | Odczytuje wiersze CSV jako słowniki |
| `newline=""` | Zalecany sposób otwierania plików dla modułu `csv` |
| `import json` | Udostępnia narzędzia JSON |
| `json.dump()` | Zapisuje dane JSON do pliku |
| `json.load()` | Odczytuje dane JSON z pliku |
| `json.dumps()` | Zamienia dane na tekst JSON |
| `json.loads()` | Zamienia tekst JSON na dane Pythona |
| `json.JSONDecodeError` | Sygnalizuje błędny JSON |

### Co potrafisz już po dziewięciu lekcjach?

Umiemy pisać programy, które korzystają ze zmiennych, warunków, pętli, list, słowników, funkcji, modułów oraz plików. Potrafimy także zapisywać uporządkowane dane w dwóch popularnych formatach i odtwarzać je podczas kolejnego uruchomienia.

### Mały sprawdzian praktyczny

Bez zaglądania do rozwiązania spróbuj stworzyć program, który:

1. zapisuje trzy produkty i ich ceny do CSV;
2. wczytuje tabelę z pliku CSV i oblicza łączną cenę;
3. zapisuje wynik do JSON jako słownik z kluczem `suma`;
4. odczytuje JSON i wypisuje wynik w konsoli.

Jeśli potrafisz zrobić te cztery kroki, masz dobrą podstawę do następnej lekcji.

---

## 23. Co dalej? — Lekcja 10

**Temat następnej lekcji: Obsługa błędów i debugowanie.**

Poznamy dokładniej:

- czym różnią się błędy składni od błędów pojawiających się podczas działania programu;
- jak czytać komunikaty o błędach (traceback);
- jak działa `try`, `except`, `else` i `finally`;
- kiedy zgłaszać własne błędy przez `raise`;
- jak testować program na poprawnych i niepoprawnych danych;
- jak znaleźć przyczynę błędu zamiast zgadywać.

**Projekt końcowy:** ulepszony program zapisujący dane, który nie kończy się nagle po wpisaniu niepoprawnej wartości.

> **Praktyczna rada:** przechowuj wszystkie lekcje w jednym folderze, ale do ćwiczeń z plikami twórz oddzielne podfoldery. Wtedy przykładowe dane z jednej lekcji nie nadpiszą przypadkiem danych z innej.
