# Python od zera — Lekcja 8

**Poziom:** nauka od podstaw  
**Temat:** praca z plikami tekstowymi — odczytywanie, zapisywanie i zapamiętywanie danych  
**Czas:** około 60–90 minut (razem z podstawowymi ćwiczeniami; projekt i trudniejsze zadania mogą zająć dodatkowy czas)  
**Potrzebujesz:** Pythona 3 oraz edytora, np. Thonny lub Visual Studio Code.

> **Jak pracować z lekcją?** Czytaj rozdziały po kolei. Każdy program przepisz do osobnego pliku `.py`, uruchom i zobacz, jaki plik tekstowy powstał na dysku. Następnie zmień jedną rzecz i uruchom ponownie. Zadania wykonuj samodzielnie, a rozwiązania sprawdź dopiero na końcu. W paczce ZIP znajdziesz gotowe przykłady i rozwiązania.

## Czego nauczysz się w tej lekcji?

Po zakończeniu lekcji będziesz umieć:

- wyjaśnić, czym różnią się dane przechowywane w zmiennej od danych zapisanych w pliku;
- utworzyć plik tekstowy i zapisać w nim informacje;
- rozróżniać tryby otwierania plików `"r"`, `"w"` i `"a"`;
- używać instrukcji `with open(...)` i wiedzieć, dlaczego jest przydatna;
- czytać zawartość pliku w całości i wiersz po wierszu;
- korzystać z `read()`, `readline()`, `readlines()`, `write()` i `strip()`;
- obsługiwać brak pliku za pomocą `try` i `except FileNotFoundError`;
- zapisywać kilka danych w jednym wierszu i odczytywać je przez `split()`;
- stworzyć **książkę kontaktów, która zachowuje dane po ponownym uruchomieniu programu**;
- samodzielnie rozwiązać 10 zadań i jedno zadanie dodatkowe.

---

## 1. Przypomnienie z poprzedniej lekcji

W lekcji 7 poznaliśmy **słowniki**. Pozwalają one przyporządkowywać informacje do konkretnych kluczy.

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

Umiemy też tworzyć funkcje:

```python
def pokaz_kontakt(imie, telefon):
    print(f"{imie}: {telefon}")

pokaz_kontakt("Ola", "123456789")
```

**Wynik:**

```text
Ola: 123456789
```

**Problem:** kiedy zakończysz działanie takiego programu i uruchomisz go ponownie, zmiany wprowadzone do słownika podczas poprzedniego uruchomienia znikną. Dlaczego? Ponieważ słownik w tej postaci znajduje się tylko w pamięci uruchomionego programu.

**Rozwiązanie:** zapiszemy dane do pliku na dysku. Dzięki temu kolejne uruchomienie programu będzie mogło je odczytać.

---

## 2. Pamięć programu a plik na dysku

Wyobraź sobie, że rozwiązujesz zadania na tablicy. Po starciu tablicy informacje znikają. To trochę przypomina dane przechowywane wyłącznie w pamięci programu.

Zeszyt, który możesz zamknąć i otworzyć następnego dnia, przypomina **plik na dysku**.

```python
imie = "Maja"
print(imie)
```

Powyższy program wyświetla imię, ale sam z siebie nie zapisuje go do pliku. Po zakończeniu działania zmienna `imie` przestaje istnieć.

Gdy zapiszemy dane do pliku `imiona.txt`, pozostaną w nim także po zamknięciu programu — dopóki pliku nie usuniemy albo nie zastąpimy jego zawartości.

### Co to jest plik tekstowy?

To plik, którego zawartość stanowią znaki tekstowe, np.:

```text
Ola
Jan
Maja
```

Każde imię jest w oddzielnym wierszu. Końce wierszy pozwalają programowi rozpoznać, gdzie kończy się jedna informacja, a zaczyna następna.

**Ważne:** plik `.py` zawiera instrukcje programu, natomiast plik `.txt` będzie w tej lekcji przechowywał jego dane.

---

## 3. Przygotowanie folderu do ćwiczeń

1. Utwórz folder o nazwie `lekcja_08`.
2. Otwórz go w edytorze.
3. Utwórz w nim plik `01_zapis.py`.
4. Do tego samego folderu zapisuj pozostałe programy.

Wiele przykładów używa nazw takich jak `notatka.txt` albo `kontakty.txt`. Są to **ścieżki względne**: Python szuka plików w bieżącym folderze roboczym, który nie zawsze musi być folderem zawierającym kod `.py`.

Możesz sprawdzić bieżący folder roboczy:

```python
import os

print(os.getcwd())
```

Jeśli plik powstanie w innym miejscu niż oczekujesz, najpierw sprawdź wynik tej instrukcji i ustaw właściwy folder uruchamiania w edytorze.

Nie musisz dziś poznawać całego modułu `os`. Korzystamy tylko z jego funkcji `getcwd()` — czyli „pokaż bieżący folder”.

---

## 4. Pierwszy zapis do pliku — `open()` i `write()`

Przepisz program:

```python
with open("powitanie.txt", "w", encoding="utf-8") as plik:
    plik.write("Cześć! To moja pierwsza notatka.\n")
    plik.write("Uczę się Pythona.\n")

print("Notatka została zapisana.")
```

**Wynik w konsoli:**

```text
Notatka została zapisana.
```

**Zawartość nowego pliku `powitanie.txt`:**

```text
Cześć! To moja pierwsza notatka.
Uczę się Pythona.
```

### Wyjaśnienie linijka po linijce

1. `open(...)` otwiera plik.
2. `"powitanie.txt"` to nazwa pliku.
3. `"w"` oznacza **zapis** (ang. *write*). Jeśli pliku nie ma, Python go utworzy.
4. `encoding="utf-8"` wybiera sposób zapisu znaków, w tym polskich liter.
5. `as plik` nadaje otwartemu plikowi nazwę, której używamy w kodzie.
6. `with` sprawia, że plik zostanie zamknięty po wyjściu z bloku, również wtedy, gdy podczas pracy wystąpi błąd.
7. `plik.write(...)` zapisuje podany tekst.
8. `\n` to specjalny znak końca wiersza. Bez niego kolejne zapisy mogą znaleźć się w jednej linii.
9. `print(...)` wyświetla komunikat **tylko w konsoli**. Nie dopisuje nic do pliku.

### Uwaga: `"w"` zastępuje poprzednią zawartość!

Uruchom program drugi raz. W `powitanie.txt` nadal zobaczysz tylko dwie linie. Dlaczego? Tryb `"w"` **czyści dotychczasową zawartość** przed nowym zapisem.

**Zasada:** nie otwieraj ważnego istniejącego pliku przez `"w"`, jeśli nie chcesz zastąpić tego, co już w nim zapisano.

---

## 5. Dopisywanie nowych danych — tryb `"a"`

A co zrobić, kiedy chcemy zachować poprzednią notatkę i dodać kolejną? Użyjemy `"a"` (ang. *append* — dopisuj na końcu).

```python
notatka = input("Wpisz nową notatkę: ")

with open("dziennik.txt", "a", encoding="utf-8") as plik:
    plik.write(notatka + "\n")

print("Dopisano notatkę.")
```

Przykładowe dwa uruchomienia programu:

```text
Wpisz nową notatkę: Dzisiaj uczę się plików.
Dopisano notatkę.
```

```text
Wpisz nową notatkę: Umiem już zapisywać tekst.
Dopisano notatkę.
```

Po obu uruchomieniach plik `dziennik.txt` zawiera:

```text
Dzisiaj uczę się plików.
Umiem już zapisywać tekst.
```

### Porównanie trybów

| Tryb | Co robi? | Gdy plik nie istnieje | Gdy plik istnieje |
|---|---|---|---|
| `"r"` | Odczytuje | Zgłasza błąd | Czyta zawartość |
| `"w"` | Zapisuje od nowa | Tworzy plik | Zastępuje zawartość |
| `"a"` | Dopisuje na końcu | Tworzy plik | Zachowuje dane i dopisuje |

Tryb `"r"` poznamy teraz.

---

## 6. Odczytywanie pliku — `read()`

Najpierw utwórz plik `wiadomosc.txt` o treści:

```text
Witaj!
To jest zapisany tekst.
```

Następnie uruchom:

```python
with open("wiadomosc.txt", "r", encoding="utf-8") as plik:
    tresc = plik.read()

print(tresc)
```

**Wynik:**

```text
Witaj!
To jest zapisany tekst.
```

**Co się wydarzyło?**

- `"r"` otwiera plik do odczytu;
- `read()` pobiera całą zawartość jako jeden napis (`str`);
- `tresc` przechowuje odczytany tekst;
- `print(tresc)` wyświetla go w konsoli.

`read()` jest wygodne dla **małych plików**. W przypadku bardzo dużych plików lepiej czytać po jednym wierszu, zamiast trzymać całą zawartość naraz w pamięci.

### `read()` a `print()`

To nie są zamienne funkcje. `read()` **pobiera tekst z pliku**, a `print()` **wyświetla tekst w konsoli**.

---

## 7. Odczyt wiersz po wierszu

Często każda linia pliku oznacza osobną informację. Przykład: trzy przedmioty szkolne w pliku `przedmioty.txt`:

```text
Matematyka
Polski
Biologia
```

Możemy je odczytać w pętli:

```python
with open("przedmioty.txt", "r", encoding="utf-8") as plik:
    for wiersz in plik:
        print(wiersz.strip())
```

**Wynik:**

```text
Matematyka
Polski
Biologia
```

### Po co `.strip()`?

Wiersze odczytywane z pliku mogą kończyć się znakiem `\n`. Funkcja `print()` sama też przechodzi do nowego wiersza. Bez usuwania końca linii mogłyby pojawić się **puste linie pomiędzy wynikami**.

`strip()` usuwa białe znaki z **początku i końca** napisu, m.in. spacje i znaki nowej linii.

```python
tekst = "  Dzień dobry!  \n"

print(tekst.strip())
```

**Wynik:**

```text
Dzień dobry!
```

Jeśli zależy Ci na zachowaniu spacji na początku i końcu właściwej treści, użyj `rstrip("\n")`, które usuwa tylko znak nowej linii z końca.

---

## 8. `readline()` i `readlines()` — co wybrać?

Dla porównania utwórzmy przykładowy plik:

```python
with open("kolory.txt", "w", encoding="utf-8") as plik:
    plik.write("czerwony\nzielony\nniebieski\n")

with open("kolory.txt", "r", encoding="utf-8") as plik:
    pierwszy = plik.readline()
    drugi = plik.readline()

print(pierwszy.strip())
print(drugi.strip())
```

**Wynik:**

```text
czerwony
zielony
```

`readline()` odczytuje **następny wiersz**. Każde kolejne wywołanie przesuwa się dalej.

`readlines()` zwraca listę wierszy:

```python
with open("kolory.txt", "r", encoding="utf-8") as plik:
    wiersze = plik.readlines()

print(len(wiersze))
print(wiersze[0].strip())
```

**Wynik:**

```text
3
czerwony
```

| Sposób | Co otrzymujemy? | Kiedy używać? |
|---|---|---|
| `read()` | Jeden napis z całą zawartością | Małe pliki |
| `readline()` | Jeden wiersz | Gdy potrzebujemy pojedynczego wiersza |
| `readlines()` | Listę wszystkich wierszy | Małe pliki, gdy potrzebna jest lista |
| `for wiersz in plik` | Wiersze po kolei | Zazwyczaj najlepszy wybór do przeglądania wielu wierszy |

**Ważne:** odczyt przesuwa pozycję w pliku. Jeśli użyjesz `read()` i spróbujesz natychmiast wywołać `read()` ponownie na tym samym otwartym pliku, drugi odczyt zwykle zwróci pusty napis — osiągnęliśmy już koniec pliku.

---

## 9. Co, jeśli plik nie istnieje?

Spróbuj odczytać `brak_pliku.txt`, którego jeszcze nie utworzyłeś:

```python
with open("brak_pliku.txt", "r", encoding="utf-8") as plik:
    print(plik.read())
```

Python zgłosi błąd `FileNotFoundError`. Nie musisz obawiać się takich komunikatów: informują, że program próbował wykonać czynność, której nie mógł ukończyć.

Potrafimy go obsłużyć dzięki poznanym już instrukcjom `try` i `except`:

```python
try:
    with open("brak_pliku.txt", "r", encoding="utf-8") as plik:
        print(plik.read())
except FileNotFoundError:
    print("Plik nie istnieje. Sprawdź nazwę i folder.")
```

**Wynik (jeśli pliku nie ma):**

```text
Plik nie istnieje. Sprawdź nazwę i folder.
```

### Jak to działa?

1. W bloku `try` Python próbuje otworzyć plik i odczytać tekst.
2. Jeśli wszystko się uda, blok `except` zostanie pominięty.
3. Jeśli pojawi się błąd `FileNotFoundError`, wykona się kod w `except`.
4. Program wyświetla zrozumiały komunikat zamiast kończyć działanie z tracebackiem.

**Uwaga:** brak pliku to nie jedyny możliwy błąd. Plik może istnieć, ale nie mieć uprawnień do odczytu. W większych programach warto osobno obsługiwać inne błędy związane z dyskiem (`OSError`).

---

## 10. Liczenie wierszy i wyszukiwanie tekstu

Przykładowy plik `zakupy.txt`:

```text
chleb
mleko
jabłka
```

Poniższy program liczy niepuste wiersze:

```python
licznik = 0

with open("zakupy.txt", "r", encoding="utf-8") as plik:
    for wiersz in plik:
        if wiersz.strip() != "":
            licznik += 1

print(f"Liczba produktów: {licznik}")
```

**Wynik:**

```text
Liczba produktów: 3
```

Możemy też sprawdzić, czy w którejś linii występuje szukane słowo:

```python
szukane = "mleko"

with open("zakupy.txt", "r", encoding="utf-8") as plik:
    for wiersz in plik:
        if szukane in wiersz.lower():
            print("Znaleziono:", wiersz.strip())
```

**Wynik:**

```text
Znaleziono: mleko
```

`lower()` zamienia litery na małe, a operator `in` sprawdza, czy jeden napis znajduje się wewnątrz drugiego.

---

## 11. Zapisywanie uporządkowanych danych

Do tej pory zapisywaliśmy po jednym napisie w wierszu. A co jeśli chcemy przechować **imię i numer telefonu** jednocześnie?

Możemy ustalić prostą umowę: oddzielamy pola znakiem `|`.

```text
Ola|123456789
Jan|987654321
Maja|555444333
```

Zapis takiego pliku:

```python
kontakty = {
    "Ola": "123456789",
    "Jan": "987654321"
}

with open("kontakty_proste.txt", "w", encoding="utf-8") as plik:
    for imie, telefon in kontakty.items():
        plik.write(f"{imie}|{telefon}\n")
```

Odczyt:

```python
kontakty = {}

with open("kontakty_proste.txt", "r", encoding="utf-8") as plik:
    for wiersz in plik:
        imie, telefon = wiersz.strip().split("|")
        kontakty[imie] = telefon

print(kontakty["Ola"])
```

**Wynik:**

```text
123456789
```

### Jak działa `split("|")`?

```python
napis = "Ola|123456789"
czesci = napis.split("|")

print(czesci)
```

**Wynik:**

```text
['Ola', '123456789']
```

Metoda `split()` rozdziela napis na listę fragmentów. Korzystaliśmy już z list, więc umiemy odczytać obie wartości.

**Ograniczenie naszego szkolnego formatu:** znak `|` nie może pojawić się wewnątrz imienia ani telefonu. Pusty lub uszkodzony wiersz też może powodować błąd. W prawdziwych aplikacjach często używa się formatów CSV i JSON; poznamy je w dalszych lekcjach. W następnym projekcie dodamy podstawową kontrolę niepoprawnych wierszy.

---
## 12. Projekt główny — książka kontaktów, która pamięta wpisy

W lekcji 7 przygotowaliśmy książkę kontaktów działającą w pamięci programu. Teraz ją rozbudujemy: **po dodaniu lub usunięciu kontaktu zapisujemy słownik do pliku**. Po następnym uruchomieniu program go odczyta.

### Co powinien umieć program?

- Wczytać zapisane kontakty przy uruchomieniu.
- Pozwolić dodać lub zmienić numer telefonu.
- Wyszukać kontakt po imieniu.
- Wyświetlić wszystkie kontakty.
- Usunąć kontakt.
- Zachować zmiany po zamknięciu programu.
- Wyświetlić informację o błędzie, jeśli zapis na dysku się nie uda.

**Uwaga:** w tej wersji zakładamy, że nazwa kontaktu jest unikalna. Ponowne dodanie tej samej nazwy oznacza zmianę numeru. Wartości takie jak `012345678` przechowujemy jako tekst, ponieważ numery telefonu nie służą do obliczeń i mogą zaczynać się od zera.

### Krok A — funkcja wczytująca kontakty

```python
PLIK = "kontakty.txt"


def wczytaj_kontakty():
    kontakty = {}

    try:
        with open(PLIK, "r", encoding="utf-8") as plik:
            for wiersz in plik:
                wiersz = wiersz.strip()

                if wiersz == "":
                    continue

                if wiersz.count("|") != 1:
                    print("Pomijam niepoprawny wiersz:", wiersz)
                    continue

                imie, telefon = wiersz.split("|")

                if imie == "" or telefon == "":
                    print("Pomijam pusty kontakt.")
                    continue

                kontakty[imie] = telefon

    except FileNotFoundError:
        return kontakty
    except OSError as blad:
        print("Nie udało się odczytać pliku:", blad)
        return None

    return kontakty
```

**Wyjaśnienie:**

1. `PLIK` zawiera nazwę pliku, dzięki czemu nie powtarzamy jej w każdym miejscu.
2. `kontakty = {}` tworzy pusty słownik.
3. `try` umożliwia przechwycenie wybranych błędów.
4. Pętla `for` przegląda plik wiersz po wierszu.
5. Puste linie są pomijane dzięki `continue`.
6. `count("|") != 1` wykrywa wiersze bez separatora albo z nadmiarem separatorów.
7. `split("|")` oddziela imię od numeru.
8. `kontakty[imie] = telefon` zapisuje odczytane dane do słownika.
9. Jeśli plik jeszcze nie istnieje, zwracamy pusty słownik — to normalne przy pierwszym uruchomieniu.
10. Jeżeli nie można odczytać pliku z innego powodu, funkcja zwraca `None` i nie powinniśmy zaczynać edycji, aby przypadkiem nie nadpisać istniejących danych.

### Krok B — funkcja zapisująca kontakty

```python
PLIK = "kontakty.txt"


def zapisz_kontakty(kontakty):
    try:
        with open(PLIK, "w", encoding="utf-8") as plik:
            for imie in sorted(kontakty):
                telefon = kontakty[imie]
                plik.write(f"{imie}|{telefon}\n")
        return True
    except OSError as blad:
        print("Błąd zapisu:", blad)
        return False
```

**Dlaczego `"w"`, a nie `"a"`?** Chcemy zapisywać **aktualny stan całej książki**. Gdybyśmy zawsze dopisywali nowe linie, usunięte kontakty pozostawałyby w starych wierszach pliku. Tryb `"w"` zastępuje więc poprzedni zapis nowym zestawem kontaktów.

`sorted(kontakty)` pozwala zapisać kontakty w kolejności alfabetycznej. `return True` oznacza, że zapis przebiegł bez zgłoszonego błędu, a `return False` — że pojawił się problem.

### Krok C — cały program

Zapisz poniższy program jako `08_ksiazka_kontaktow_z_plikiem.py`:

```python
PLIK = "kontakty.txt"


def wczytaj_kontakty():
    kontakty = {}

    try:
        with open(PLIK, "r", encoding="utf-8") as plik:
            for wiersz in plik:
                wiersz = wiersz.strip()
                if wiersz == "":
                    continue
                if wiersz.count("|") != 1:
                    print("Pomijam błędny wiersz:", wiersz)
                    continue
                imie, telefon = wiersz.split("|")
                if imie == "" or telefon == "":
                    continue
                kontakty[imie] = telefon
    except FileNotFoundError:
        return kontakty
    except OSError as blad:
        print("Nie można odczytać kontaktów:", blad)
        return None

    return kontakty


def zapisz_kontakty(kontakty):
    try:
        with open(PLIK, "w", encoding="utf-8") as plik:
            for imie in sorted(kontakty):
                plik.write(f"{imie}|{kontakty[imie]}\n")
        return True
    except OSError as blad:
        print("Nie można zapisać kontaktów:", blad)
        return False


def uruchom_ksiazke(kontakty):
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

            if not imie or not telefon or "|" in imie or "|" in telefon:
                print("Podaj imię i telefon bez znaku |.")
                continue

            kontakty[imie] = telefon
            if zapisz_kontakty(kontakty):
                print("Kontakt zapisany na dysku.")
            else:
                print("Zmiana jest w pamięci, ale nie została zapisana.")

        elif wybor == "2":
            imie = input("Szukane imię: ").strip()
            if imie in kontakty:
                print(f"{imie}: {kontakty[imie]}")
            else:
                print("Nie znaleziono kontaktu.")

        elif wybor == "3":
            if not kontakty:
                print("Książka kontaktów jest pusta.")
            else:
                for imie in sorted(kontakty):
                    print(f"{imie}: {kontakty[imie]}")

        elif wybor == "4":
            imie = input("Imię do usunięcia: ").strip()
            if imie in kontakty:
                del kontakty[imie]
                if zapisz_kontakty(kontakty):
                    print("Kontakt usunięty i zapisany na dysku.")
                else:
                    print("Nie udało się zapisać usunięcia na dysku.")
            else:
                print("Nie ma takiego kontaktu.")

        elif wybor == "5":
            print("Do zobaczenia!")
            break

        else:
            print("Wybierz liczbę od 1 do 5.")


kontakty = wczytaj_kontakty()

if kontakty is None:
    print("Program zakończony: nie chcemy nadpisać nieodczytanego pliku.")
else:
    uruchom_ksiazke(kontakty)
```

### Przykładowe działanie

```text
=== KSIĄŻKA KONTAKTÓW ===
1. Dodaj lub zmień kontakt
2. Znajdź kontakt
3. Pokaż wszystkie kontakty
4. Usuń kontakt
5. Zakończ
Wybierz opcję: 1
Imię: Ola
Telefon: 012345678
Kontakt zapisany na dysku.
```

Po zakończeniu i ponownym uruchomieniu programu wybierz opcję `3`:

```text
Ola: 012345678
```

Jeśli wpis nie zniknął, **osiągnąłeś najważniejszy cel tej lekcji: trwały zapis danych**.

### Przeprowadź cztery testy

1. Dodaj kontakt `Ola` z numerem `012345678`, zamknij program, uruchom ponownie i sprawdź wpis.
2. Zmień numer `Ola`, uruchom program jeszcze raz i zobacz, czy pozostała nowa wartość.
3. Usuń `Ola` i sprawdź, czy zniknęła po kolejnym uruchomieniu.
4. Otwórz `kontakty.txt` w edytorze, wpisz w oddzielnej linii `błędny_wiersz` i sprawdź, czy program go pominie.

**Ważne ograniczenie:** to szkolny projekt. Zwykły zapis przez `"w"` nie chroni przed np. przerwą zasilania w trakcie zapisywania i nie obsługuje nazw zawierających `|`. W większych aplikacjach stosuje się bezpieczniejsze formaty i sposób zapisu.

---

## 13. Mini-projekt — prosty dziennik szkolny

Napiszemy jeszcze krótszy program, który dopisuje do pliku kolejne notatki.

```python
while True:
    notatka = input("Notatka (lub 'koniec'): ").strip()

    if notatka.lower() == "koniec":
        break

    if notatka:
        with open("moj_dziennik.txt", "a", encoding="utf-8") as plik:
            plik.write(notatka + "\n")

print("Zapisane dotychczasowe notatki:")

try:
    with open("moj_dziennik.txt", "r", encoding="utf-8") as plik:
        for wiersz in plik:
            print("-", wiersz.strip())
except FileNotFoundError:
    print("Dziennik jest pusty.")
```

**Co sprawdzić?** Dodaj dwie notatki, zakończ program i uruchom go ponownie. Sprawdź, czy poprzednie notatki wciąż istnieją.

---

## 14. Typowe błędy początkujących

### Błąd 1. Niezamierzone usunięcie zawartości pliku

```python
with open("wazne_notatki.txt", "w", encoding="utf-8") as plik:
    plik.write("Nowa treść\n")
```

Ten kod **zastąpi poprzednią zawartość** istniejącego pliku. Jeśli chcesz coś tylko dopisać, użyj `"a"`.

### Błąd 2. Brak `\n` przy zapisywaniu kilku wierszy

```python
with open("liczby.txt", "w", encoding="utf-8") as plik:
    plik.write("10")
    plik.write("20")
```

Powstanie:

```text
1020
```

Poprawka: dodaj `"\n"` po każdej zapisanej wartości.

### Błąd 3. Pomylenie `print()` z `write()`

```python
with open("wynik.txt", "w", encoding="utf-8") as plik:
    print("To pojawi się w konsoli")
    plik.write("To trafi do pliku\n")
```

`print()` bez parametru `file` wypisuje do konsoli. `plik.write()` zapisuje do pliku.

### Błąd 4. Próba odczytu nieistniejącego pliku

Otwieranie w trybie `"r"` wymaga istniejącego pliku. Obsłuż `FileNotFoundError` albo najpierw utwórz odpowiedni plik.

### Błąd 5. Błędna ścieżka do pliku

`"notatka.txt"` jest ścieżką względną. Python może szukać tego pliku w innym folderze, niż się spodziewasz. Sprawdź bieżący folder roboczy za pomocą `os.getcwd()`.

### Błąd 6. Nieprawidłowe dane w pliku

Przykład:

```text
Ola|123456789
Źle zapisany kontakt
Jan|987654321
```

Wiersz `Źle zapisany kontakt` nie ma separatora `|`. Zanim wywołasz `split()` i spróbujesz przypisać wynik do dwóch zmiennych, sprawdź jego poprawność.

### Błąd 7. Zapis liczby bez zamiany na tekst

Metoda `write()` oczekuje napisu:

```python
punkty = 42

with open("punkty.txt", "w", encoding="utf-8") as plik:
    plik.write(str(punkty) + "\n")
```

`str(punkty)` zamienia liczbę na napis. Podczas odczytu można użyć `int(...)`, jeśli chcemy ponownie wykonywać obliczenia.

---

## 15. Dobre nawyki przy pracy z plikami

1. **Używaj `with open(...)`** — nie musisz pamiętać o ręcznym zamykaniu pliku.
2. **Podawaj `encoding="utf-8"`** dla plików tekstowych, szczególnie z polskimi znakami.
3. **Sprawdzaj tryb otwarcia** — `"w"` może bezpowrotnie zastąpić dane.
4. **Nie zakładaj, że plik istnieje** — obsługuj brak pliku tam, gdzie to normalna sytuacja.
5. **Rozdzielaj dane jasno** — np. jedna informacja w jednym wierszu.
6. **Sprawdzaj dane** — plik też może zawierać błędne lub puste wiersze.
7. **Nie traktuj pliku `.txt` jak bezpiecznego sejfu** — nie przechowuj w nim haseł i innych poufnych informacji otwartym tekstem.
8. **Testuj ponowne uruchomienie** — zapis danych działa naprawdę dopiero wtedy, gdy program potrafi je odczytać później.

---

## 16. Sprawdź, czy rozumiesz pojęcia

Spróbuj odpowiedzieć własnymi słowami, bez zaglądania do teorii:

1. Dlaczego słownik utworzony w programie nie wystarcza do zachowania zmian po zamknięciu aplikacji?
2. Do czego służy `with`?
3. Czym różni się tryb `"w"` od `"a"`?
4. Kiedy przyda się `for wiersz in plik` zamiast `read()`?
5. Co zwraca `readlines()`?
6. Dlaczego dodajemy `"\n"` do tekstu zapisywanego przez `write()`?
7. Co oznacza `FileNotFoundError`?
8. Jak działa `split("|")`?
9. Po co zapisujemy numery telefonów jako napisy?
10. Dlaczego otwarcie pliku w trybie `"w"` może być niebezpieczne?

---

## 17. Zadania do samodzielnego wykonania

**Instrukcja:** wykonaj zadania we własnych plikach `.py`. Nie zaglądaj od razu do rozwiązań. Niektóre zadania tworzą pliki `.txt` — otwórz je również w edytorze i sprawdź zawartość. Przy zadaniach używaj odrębnych folderów, żeby przypadkowo nie zastąpić plików z poprzednich ćwiczeń.

### Zadanie 1 — Pierwszy zeszyt

Napisz program tworzący plik `moje_dane.txt`, w którym w trzech oddzielnych wierszach znajdą się: imię, ulubiony przedmiot szkolny i ulubiony kolor. Po zapisaniu wypisz komunikat `Dane zapisane.`

**Podpowiedź:** użyj `"w"`, `write()` i `"\n"`.

### Zadanie 2 — Codzienna notatka

Program ma zapytać użytkownika o jedną notatkę i **dopisać ją** do `notatki.txt`, zachowując starsze wpisy. Uruchom go dwa razy i zobacz oba wpisy w pliku.

**Podpowiedź:** użyj trybu `"a"`.

### Zadanie 3 — Czytamy wiadomość

Program ma odczytać cały plik `wiadomosc.txt` i wyświetlić jego treść. Jeśli plik nie istnieje, powinien wyświetlić komunikat `Brak pliku z wiadomością.`

**Podpowiedź:** `read()` i `except FileNotFoundError`.

### Zadanie 4 — Ile jest produktów?

Załóż, że plik `produkty.txt` zawiera nazwy produktów, po jednej w każdym wierszu. Policz **niepuste** wiersze i pokaż `Liczba produktów: ...`. Program ma działać poprawnie również wtedy, kiedy w pliku występują puste linie.

**Podpowiedź:** sprawdzaj `wiersz.strip() != ""`.

### Zadanie 5 — Wyszukiwarka słowa

W pliku `zdania.txt` zapisano kilka zdań, po jednym w wierszu. Zapytaj użytkownika o szukane słowo i wyświetl wszystkie wiersze, które zawierają wpisany fragment, **bez rozróżniania wielkich i małych liter**. Pusta fraza ma być odrzucona komunikatem.

**Przykład:** szukanie `kot` pasuje do wiersza `Mój Kot śpi na kanapie.`

### Zadanie 6 — Oceny z pliku

Utwórz plik `oceny.txt` zawierający po jednej **poprawnej ocenie całkowitej** w każdej niepustej linii, np. `3`, `4`, `5`. Oblicz średnią z ocen, wypisz ją z dokładnością do dwóch miejsc po przecinku. Dla pustego pliku wyświetl `Brak ocen.`

**Podpowiedź:** `int()`, suma, licznik i `if licznik > 0`.

### Zadanie 7 — Trwała lista zakupów

Program powinien wyświetlać menu: `1. Dodaj produkt`, `2. Pokaż listę`, `3. Koniec`. Dopisywanie produktu ma zachowywać poprzednie wpisy w `zakupy.txt`. Lista ma dać się odczytać nawet po ponownym uruchomieniu programu.

**Podpowiedź:** połącz `while`, `input()`, `"a"` i `"r"`.

### Zadanie 8 — Wydatki

W pliku `wydatki.txt` znajdują się ceny, np.:

```text
12.50
7.00
20.25
```

Policz ich sumę i wyświetl ją z dokładnością do dwóch miejsc po przecinku. Puste linie pomijaj. Zakładamy, że wszystkie pozostałe linie zawierają poprawne liczby w zapisie z kropką.

**Oczekiwany wynik dla podanych danych:** `Suma wydatków: 39.75 zł`.

### Zadanie 9 — Odczyt książki kontaktów

Utwórz plik `telefony.txt` z wpisami w formacie `imię|numer`, np. `Ola|012345678`. Program ma wczytać dane do słownika, pominąć puste i niepoprawne linie, a potem zapytać o imię i wyświetlić numer lub komunikat `Brak kontaktu.`

### Zadanie 10 — Rozbudowa projektu: edycja i zapis

Przygotuj program, który wczytuje `kontakty.txt` w formacie `imię|numer`, umożliwia dodanie lub zmianę kontaktu, usunięcie wpisu, wyświetlenie wszystkich danych oraz zapisanie bieżącej zawartości pliku. Upewnij się, że program **nie gubi zmian po ponownym uruchomieniu**.

**Podpowiedź:** skorzystaj ze struktury projektu głównego, ale spróbuj napisać własne funkcje.

### Zadanie dodatkowe — Posortowany eksport kontaktów

Napisz program, który odczyta `kontakty.txt`, odrzuci błędne linie, a następnie zapisze poprawne kontakty alfabetycznie w osobnym pliku `kontakty_posortowane.txt`. Nie zmieniaj oryginalnego pliku.

---

## 18. Co wyświetli ten program? — sprawdź rozumienie

**Pytanie 1.** Co pojawi się w konsoli, a co znajdzie się w pliku?

```python
with open("test1.txt", "w", encoding="utf-8") as plik:
    plik.write("Ala\n")

print("Gotowe")
```

**Pytanie 2.** Jaką zawartość będzie miał plik po wykonaniu programu?

```python
with open("test2.txt", "w", encoding="utf-8") as plik:
    plik.write("A\n")

with open("test2.txt", "w", encoding="utf-8") as plik:
    plik.write("B\n")
```

**Pytanie 3.** Jaką zawartość będzie miał plik po wykonaniu programu?

```python
with open("test3.txt", "w", encoding="utf-8") as plik:
    plik.write("A\n")

with open("test3.txt", "a", encoding="utf-8") as plik:
    plik.write("B\n")
```

**Pytanie 4.** Co wyświetli konsola?

```python
with open("test4.txt", "w", encoding="utf-8") as plik:
    plik.write("kot\n")
    plik.write("pies\n")

with open("test4.txt", "r", encoding="utf-8") as plik:
    wiersze = plik.readlines()

print(len(wiersze))
```

**Pytanie 5.** Co wyświetli konsola?

```python
with open("test5.txt", "w", encoding="utf-8") as plik:
    plik.write("  Kot  \n")

with open("test5.txt", "r", encoding="utf-8") as plik:
    wiersz = plik.readline()

print(wiersz.strip().lower())
```

**Pytanie 6.** Co wyświetli konsola?

```python
with open("test6.txt", "w", encoding="utf-8") as plik:
    plik.write("Ola|123\n")

with open("test6.txt", "r", encoding="utf-8") as plik:
    wiersz = plik.readline().strip()

imie, numer = wiersz.split("|")
print(numer, imie)
```

**Zapisz odpowiedzi przed uruchomieniem kodu.** Następnie uruchom każdy przykład i porównaj wynik z własną prognozą.

---
## 19. Rozwiązania zadań — zajrzyj po samodzielnej próbie

Poniższe programy są **przykładowymi rozwiązaniami**. To normalne, że Twój kod może wyglądać inaczej. Najważniejsze, aby wykonywał polecenie poprawnie. Każde zadanie uruchamiaj w osobnym folderze, aby pliki z jednego ćwiczenia nie mieszały się z innymi.

### Rozwiązanie 1 — Pierwszy zeszyt

```python
imie = "Ola"
przedmiot = "Matematyka"
kolor = "niebieski"

with open("moje_dane.txt", "w", encoding="utf-8") as plik:
    plik.write(imie + "\n")
    plik.write(przedmiot + "\n")
    plik.write(kolor + "\n")

print("Dane zapisane.")
```

**Wyjaśnienie:** `"w"` tworzy plik lub zastępuje jego starą zawartość. Każda instrukcja `write()` kończy się znakiem `\n`, dlatego dane zajmują trzy wiersze.

### Rozwiązanie 2 — Codzienna notatka

```python
notatka = input("Wpisz notatkę: ")

with open("notatki.txt", "a", encoding="utf-8") as plik:
    plik.write(notatka + "\n")

print("Notatka dopisana.")
```

**Wyjaśnienie:** tryb `"a"` zachowuje wcześniejsze wpisy i dopisuje nową linię na końcu. Po kilku uruchomieniach powstaje dziennik notatek.

### Rozwiązanie 3 — Czytamy wiadomość

```python
try:
    with open("wiadomosc.txt", "r", encoding="utf-8") as plik:
        tresc = plik.read()
    print(tresc)
except FileNotFoundError:
    print("Brak pliku z wiadomością.")
```

**Wyjaśnienie:** `read()` pobiera pełną treść do zmiennej `tresc`. `except FileNotFoundError` obsługuje sytuację, gdy nie ma pliku o podanej nazwie.

### Rozwiązanie 4 — Ile jest produktów?

```python
liczba = 0

with open("produkty.txt", "r", encoding="utf-8") as plik:
    for wiersz in plik:
        if wiersz.strip() != "":
            liczba += 1

print(f"Liczba produktów: {liczba}")
```

**Wyjaśnienie:** `strip()` usuwa puste znaki z obu końców wiersza. Jeśli po tej operacji coś zostaje, zwiększamy licznik.

### Rozwiązanie 5 — Wyszukiwarka słowa

```python
szukane = input("Czego szukasz? ").strip().lower()

if szukane == "":
    print("Podaj niepustą frazę.")
else:
    with open("zdania.txt", "r", encoding="utf-8") as plik:
        for wiersz in plik:
            if szukane in wiersz.lower():
                print(wiersz.strip())
```

**Wyjaśnienie:** `lower()` po obu stronach porównania sprawia, że wielkość liter nie ma znaczenia. `in` sprawdza występowanie fragmentu tekstu w całym wierszu.

### Rozwiązanie 6 — Oceny z pliku

```python
suma = 0
licznik = 0

with open("oceny.txt", "r", encoding="utf-8") as plik:
    for wiersz in plik:
        tekst = wiersz.strip()
        if tekst != "":
            suma += int(tekst)
            licznik += 1

if licznik > 0:
    srednia = suma / licznik
    print(f"Średnia: {srednia:.2f}")
else:
    print("Brak ocen.")
```

**Wyjaśnienie:** `int(tekst)` zamienia napis na liczbę. Zakładamy poprawność wszystkich niepustych wierszy. Warunek `licznik > 0` zabezpiecza przed dzieleniem przez zero.

### Rozwiązanie 7 — Trwała lista zakupów

```python
while True:
    print("\n1. Dodaj produkt")
    print("2. Pokaż listę")
    print("3. Koniec")
    wybor = input("Wybór: ").strip()

    if wybor == "1":
        produkt = input("Produkt: ").strip()
        if produkt:
            with open("zakupy.txt", "a", encoding="utf-8") as plik:
                plik.write(produkt + "\n")
            print("Dodano.")
        else:
            print("Nazwa produktu nie może być pusta.")

    elif wybor == "2":
        try:
            with open("zakupy.txt", "r", encoding="utf-8") as plik:
                print("Lista zakupów:")
                for wiersz in plik:
                    if wiersz.strip():
                        print("-", wiersz.strip())
        except FileNotFoundError:
            print("Lista jest jeszcze pusta.")

    elif wybor == "3":
        print("Do zobaczenia!")
        break

    else:
        print("Nie ma takiej opcji.")
```

**Wyjaśnienie:** menu działa dzięki pętli `while`. Program dopisuje dane w trybie `"a"`, a przy przeglądaniu otwiera plik przez `"r"`.

### Rozwiązanie 8 — Wydatki

```python
suma = 0.0

with open("wydatki.txt", "r", encoding="utf-8") as plik:
    for wiersz in plik:
        tekst = wiersz.strip()
        if tekst != "":
            suma += float(tekst)

print(f"Suma wydatków: {suma:.2f} zł")
```

**Wyjaśnienie:** `float()` zamienia zapis z kropką dziesiętną na liczbę. `:.2f` formatuje wynik do dwóch miejsc po przecinku w rozumieniu liczby cyfr po separatorze dziesiętnym (w zapisie Pythona wyświetlana jest kropka).

### Rozwiązanie 9 — Odczyt książki kontaktów

```python
kontakty = {}

with open("telefony.txt", "r", encoding="utf-8") as plik:
    for wiersz in plik:
        wiersz = wiersz.strip()
        if wiersz == "" or wiersz.count("|") != 1:
            continue
        imie, telefon = wiersz.split("|")
        if imie != "" and telefon != "":
            kontakty[imie] = telefon

szukane = input("Podaj imię: ").strip()

if szukane in kontakty:
    print(f"Numer: {kontakty[szukane]}")
else:
    print("Brak kontaktu.")
```

**Wyjaśnienie:** `count("|")` sprawdza liczbę separatorów, a `split("|")` rozdziela zapis na dwa pola. Nieprawidłowe linie są pomijane.

### Rozwiązanie 10 — Rozbudowa projektu: edycja i zapis

```python
PLIK = "kontakty.txt"


def wczytaj():
    dane = {}
    try:
        with open(PLIK, "r", encoding="utf-8") as plik:
            for wiersz in plik:
                wiersz = wiersz.strip()
                if wiersz.count("|") == 1:
                    imie, telefon = wiersz.split("|")
                    if imie and telefon:
                        dane[imie] = telefon
    except FileNotFoundError:
        pass
    return dane


def zapisz(dane):
    with open(PLIK, "w", encoding="utf-8") as plik:
        for imie in sorted(dane):
            plik.write(f"{imie}|{dane[imie]}\n")


def menu():
    dane = wczytaj()

    while True:
        print("\n1. Dodaj/zmień  2. Usuń  3. Pokaż  4. Koniec")
        wybor = input("Wybór: ").strip()

        if wybor == "1":
            imie = input("Imię: ").strip()
            telefon = input("Telefon: ").strip()
            if imie and telefon and "|" not in imie and "|" not in telefon:
                dane[imie] = telefon
                zapisz(dane)
                print("Zapisano.")
            else:
                print("Niepoprawne dane.")

        elif wybor == "2":
            imie = input("Imię do usunięcia: ").strip()
            if imie in dane:
                del dane[imie]
                zapisz(dane)
                print("Usunięto.")
            else:
                print("Brak kontaktu.")

        elif wybor == "3":
            if not dane:
                print("Brak kontaktów.")
            for imie in sorted(dane):
                print(f"{imie}: {dane[imie]}")

        elif wybor == "4":
            break

        else:
            print("Wybierz opcję od 1 do 4.")


menu()
```

**Wyjaśnienie:** `wczytaj()` tworzy słownik z danych zapisanych na dysku; `zapisz()` aktualizuje cały plik; `menu()` obsługuje wybór użytkownika. To krótszy wariant projektu głównego. **Dla uproszczenia** obsługuje brak pliku przy pierwszym uruchomieniu, ale nie obsługuje innych błędów wejścia/wyjścia. W bardziej niezawodnym programie warto dodać obsługę `OSError`, tak jak w projekcie głównym.

### Rozwiązanie zadania dodatkowego — Posortowany eksport

```python
kontakty = {}

with open("kontakty.txt", "r", encoding="utf-8") as plik:
    for wiersz in plik:
        wiersz = wiersz.strip()
        if wiersz.count("|") != 1:
            continue
        imie, telefon = wiersz.split("|")
        if imie and telefon:
            kontakty[imie] = telefon

with open("kontakty_posortowane.txt", "w", encoding="utf-8") as plik:
    for imie in sorted(kontakty):
        plik.write(f"{imie}|{kontakty[imie]}\n")

print("Utworzono posortowaną kopię kontaktów.")
```

**Wyjaśnienie:** oryginalny plik otwieramy tylko w trybie `"r"`, więc go nie zmieniamy. Wynik trafia do nowego pliku, a `sorted(...)` porządkuje klucze słownika.

---

## 20. Odpowiedzi — „Co wyświetli ten program?”

**Pytanie 1.** W konsoli pojawi się:

```text
Gotowe
```

W pliku `test1.txt` będzie jeden wiersz: `Ala`.

**Pytanie 2.** W pliku `test2.txt` będzie tylko `B`, ponieważ drugie otwarcie w trybie `"w"` zastępuje poprzednią zawartość.

**Pytanie 3.** W pliku `test3.txt` będą dwa wiersze: najpierw `A`, a pod nim `B`. Tryb `"a"` dopisuje tekst.

**Pytanie 4.** Wynik:

```text
2
```

`readlines()` zwróci listę dwóch wierszy, a `len(...)` policzy elementy listy.

**Pytanie 5.** Wynik:

```text
kot
```

`strip()` usuwa spacje i znak nowej linii, a `lower()` zamienia literę `K` na `k`.

**Pytanie 6.** Wynik:

```text
123 Ola
```

`split("|")` rozdziela tekst na imię i numer. `print(numer, imie)` wypisuje je w odwrotnej kolejności.

---

## 21. Podsumowanie lekcji

Najważniejsze rzeczy do zapamiętania:

| Polecenie | Znaczenie |
|---|---|
| `open("plik.txt", "r", encoding="utf-8")` | Otwiera istniejący plik do odczytu |
| `open("plik.txt", "w", encoding="utf-8")` | Tworzy lub zastępuje plik |
| `open("plik.txt", "a", encoding="utf-8")` | Dopisuje do pliku |
| `with ... as plik:` | Zapewnia zamknięcie pliku po zakończeniu bloku |
| `plik.write("tekst")` | Zapisuje tekst |
| `plik.read()` | Odczytuje całą zawartość |
| `plik.readline()` | Odczytuje jeden kolejny wiersz |
| `plik.readlines()` | Zwraca listę wierszy |
| `for wiersz in plik:` | Przegląda wiersze po kolei |
| `wiersz.strip()` | Usuwa białe znaki z początku i końca |
| `tekst.split("|")` | Rozdziela tekst na listę części |
| `except FileNotFoundError:` | Obsługuje brak pliku |

### Co potrafisz już po ośmiu lekcjach?

Znasz zmienne, warunki, pętle, napisy, listy, funkcje, moduły, słowniki, krotki i teraz **zapis danych do plików**. Możesz już tworzyć programy, które nie tylko obliczają i wyświetlają informacje, ale również **zapamiętują je między uruchomieniami**.

### Mały sprawdzian praktyczny

Bez zaglądania do rozwiązań spróbuj napisać program, który:

1. pyta o imię użytkownika;
2. dopisuje imię do pliku `uczestnicy.txt`;
3. odczytuje wszystkie zapisane imiona;
4. wyświetla liczbę niepustych wpisów.

Jeśli potrafisz to zrobić i wyjaśnić działanie każdej linijki, opanowałeś główny cel lekcji.

---

## 22. Co dalej? — Lekcja 9

W kolejnej lekcji zajmiemy się **formatami danych CSV i JSON**. Zobaczysz, jak zapisywać bardziej złożone informacje bez ręcznego oddzielania pól znakiem `|`. Poznamy podstawy modułów `csv` i `json`, a książkę kontaktów przygotujemy do przechowywania danych w wygodniejszym formacie.

**Powodzenia!** W programowaniu najwięcej uczysz się wtedy, gdy uruchamiasz kod, zmieniasz go i samodzielnie sprawdzasz wyniki.
