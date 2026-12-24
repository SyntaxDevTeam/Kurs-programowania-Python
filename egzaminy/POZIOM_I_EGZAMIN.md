# Python od zera — Egzamin końcowy, poziom I

**Poziom:** podstawowy — podsumowanie lekcji 1–10  
**Temat:** sprawdzian wiedzy, praktyczne zadania programistyczne i projekt zaliczeniowy  
**Czas:** około 180–240 minut (można rozłożyć na dwa spotkania)  
**Potrzebujesz:** Pythona 3 oraz edytora, np. Thonny lub Visual Studio Code.

> **Arkusz egzaminacyjny — bez odpowiedzi.** Rozwiązania znajdują się w osobnym pliku. Zadania wykonaj samodzielnie przed otwarciem klucza.

## Informacje organizacyjne

- **Zakres:** zmienne, dane wejściowe, warunki, pętle, napisy, listy, słowniki, krotki, funkcje, `math`, pliki tekstowe, CSV, JSON oraz podstawowa obsługa błędów.
- **Ocenianie:** część A — 20 pkt, część B — 50 pkt, część C — 30 pkt. Łącznie **100 punktów**.
- **Zasady:** używaj tylko poznanych zagadnień i modułów biblioteki standardowej (`math`, `csv`, `json`). Nie musisz instalować dodatkowych pakietów.
- **Format pracy:** odpowiedzi do teorii zapisz jako `1A, 2C, ...`; każdy program praktyczny zapisz w osobnym pliku `.py`; projekt w pliku `dziennik_ocen.py`.
- **Dane wejściowe:** jeżeli zadanie nie mówi inaczej, zakładamy, że użytkownik podaje liczbę w prawidłowym formacie. Przy pytaniach z tekstem można stosować polskie znaki.
- **Punktowanie:** w zadaniach praktycznych liczy się działanie programu i spełnienie wymagań. Inny poprawny sposób rozwiązania jest akceptowany.

## Część A — teoria i rozumienie kodu (20 punktów)

Każde pytanie jest warte **1 punkt**. Zaznacz **jedną prawidłową odpowiedź** spośród A–D. Nie uruchamiaj kodu — spróbuj najpierw samodzielnie przewidzieć wynik.

### Pytanie 1

Co pojawi się w konsoli po `print("Cześć")`?

- **A.** `Cześć`
- **B.** `"Cześć"` razem z cudzysłowami
- **C.** `print("Cześć")`
- **D.** Nic się nie pojawi

### Pytanie 2

Jaki typ wartości zwraca `input()`?

- **A.** `int`
- **B.** `float`
- **C.** `str`
- **D.** `bool`

### Pytanie 3

Co się stanie po wykonaniu `int("abc")`?

- **A.** Powstanie liczba `0`
- **B.** Wystąpi `ValueError`
- **C.** Wystąpi `ZeroDivisionError`
- **D.** Powstanie napis `"abc"`

### Pytanie 4

Co wyświetli poniższy fragment kodu?

```python
x = 7
if x >= 10:
    print("A")
else:
    print("B")
```

- **A.** `A`
- **B.** `A` oraz `B`
- **C.** Nic
- **D.** `B`

### Pytanie 5

Kiedy wyrażenie `warunek1 and warunek2` jest prawdziwe?

- **A.** Gdy oba warunki są prawdziwe
- **B.** Gdy pierwszy warunek jest fałszywy
- **C.** Gdy choć jeden warunek jest prawdziwy
- **D.** Zawsze

### Pytanie 6

Jaki wynik daje `7 % 3`?

- **A.** `2`
- **B.** `1`
- **C.** `3`
- **D.** `2.3333`

### Pytanie 7

Jakie liczby wypisze `for i in range(1, 4): print(i)`?

- **A.** `1, 2, 3, 4`
- **B.** `0, 1, 2, 3`
- **C.** `1, 2, 3`
- **D.** `2, 3, 4`

### Pytanie 8

Kiedy powtarza się blok instrukcji w pętli `while`?

- **A.** Tylko jeden raz
- **B.** Zawsze dokładnie 10 razy
- **C.** Tylko gdy warunek jest fałszywy
- **D.** Dopóki warunek pozostaje prawdziwy

### Pytanie 9

Co robi instrukcja `break` użyta wewnątrz pętli?

- **A.** Kończy bieżącą pętlę
- **B.** Pomija tylko jedną iterację
- **C.** Uruchamia pętlę od początku
- **D.** Kończy jedynie instrukcję `if`

### Pytanie 10

Jaki znak zwróci wyrażenie `"kot"[1]`?

- **A.** `k`
- **B.** `o`
- **C.** `t`
- **D.** Błąd indeksu

### Pytanie 11

Jaki jest wynik `len([3, 5, 7])`?

- **A.** `7`
- **B.** `15`
- **C.** `3`
- **D.** `2`

### Pytanie 12

Co robi `lista.append(9)`?

- **A.** Usuwa liczbę 9
- **B.** Sortuje listę
- **C.** Zamienia pierwszy element na 9
- **D.** Dodaje 9 na koniec listy

### Pytanie 13

Co zwróci `d.get("wiek")`, gdy `d = {"imie": "Ala"}`?

- **A.** `None`
- **B.** `0`
- **C.** `"Ala"`
- **D.** Błąd `KeyError`

### Pytanie 14

Co się stanie przy próbie wykonania `krotka[0] = 8`, gdy `krotka = (1, 2)`?

- **A.** Element zmieni się na 8
- **B.** Wystąpi `TypeError`
- **C.** Zostanie dodany nowy element
- **D.** Zostanie usunięty pierwszy element

### Pytanie 15

Po co używamy `return` we własnej funkcji?

- **A.** Aby wyświetlić wynik w konsoli
- **B.** Aby utworzyć pętlę
- **C.** Aby zwrócić wartość do miejsca wywołania
- **D.** Aby wczytać tekst od użytkownika

### Pytanie 16

Co zwróci `math.sqrt(81)` po wcześniejszym `import math`?

- **A.** `81`
- **B.** `6561`
- **C.** `8.1`
- **D.** `9.0`

### Pytanie 17

Jaka jest przybliżona wartość `math.sin(math.radians(30))`?

- **A.** `0.5`
- **B.** `1.0`
- **C.** `0.0`
- **D.** `30.0`

### Pytanie 18

Co oznacza tryb `"a"` w `open("notatki.txt", "a")`?

- **A.** Odczyt bez zapisu
- **B.** Dopisywanie na końcu pliku
- **C.** Usunięcie pliku
- **D.** Nadpisanie całej istniejącej treści

### Pytanie 19

Jakie wartości zwraca przy kolejnych wierszach `csv.DictReader(plik)` dla CSV z nagłówkiem?

- **A.** Liczby całkowite
- **B.** Pojedyncze litery
- **C.** Słowniki, których klucze pochodzą z nagłówków
- **D.** Zawsze puste listy

### Pytanie 20

Do czego służy `json.dump(dane, plik)`?

- **A.** Do usuwania pliku
- **B.** Do odczytywania JSON z pliku
- **C.** Do obliczania sumy wartości
- **D.** Do zapisania danych w formacie JSON do otwartego pliku

## Część B — zadania programistyczne (50 punktów)

Każde z dziesięciu zadań jest warte **5 punktów**. Zapisz rozwiązania w plikach `Z01.py`–`Z10.py`. W zadaniach ze wskazanym formatem wypisywania stosuj podaną liczbę miejsc po przecinku.

### Zadanie 1 — Ile lat za rok? (5 pkt)

Napisz program, który pobiera **imię** oraz **wiek w pełnych latach** i wyświetla, ile lat użytkownik będzie mieć za rok. Zakładamy poprawną, nieujemną liczbę całkowitą.

**Przykładowe uruchomienie:**

```text
Podaj imię: Ola
Podaj wiek: 16
Ola, za rok będziesz mieć 17 lat.
```

### Zadanie 2 — Rabat w sklepie (5 pkt)

Program pobiera kwotę zakupów w złotych. Jeśli wynosi ona **co najmniej 100 zł**, klient otrzymuje **10% rabatu**. W przeciwnym razie płaci całą kwotę. Dla kwoty ujemnej program wyświetla `Kwota nie może być ujemna.` i nie wylicza płatności. Wypisz kwotę z dwoma miejscami po przecinku.

**Przykład dla 120 zł:**

```text
Podaj kwotę zakupów: 120
Do zapłaty: 108.00 zł
```

### Zadanie 3 — Suma liczb parzystych (5 pkt)

Pobierz dodatnią liczbę całkowitą `n`. Użyj **pętli `for`**, aby obliczyć sumę wszystkich liczb parzystych od 1 do `n` włącznie. Nie wpisuj sumy na stałe.

**Przykład:** dla `n = 8` suma wynosi `2 + 4 + 6 + 8 = 20`.

```text
Podaj n: 8
Suma liczb parzystych: 20
```

### Zadanie 4 — Licznik samogłosek (5 pkt)

Pobierz napis od użytkownika i policz, ile jest w nim samogłosek z zestawu **`a, e, i, o, u, y`**. Nie rozróżniaj wielkości liter. Na potrzeby tego zadania nie liczymy osobno polskich liter `ą, ę, ó`.

**Przykład:**

```text
Podaj tekst: Ala ma kota
Liczba samogłosek: 5
```

### Zadanie 5 — Oceny w liście (5 pkt)

Dla listy zapisanej w programie:

```python
oceny = [5, 3, 4, 2, 5]
```

Oblicz **średnią arytmetyczną** i znajdź **najwyższą ocenę**. Średnią wypisz z dwoma miejscami po przecinku. Nie zmieniaj danych w liście.

**Oczekiwany wynik:**

```text
Średnia: 3.80
Najwyższa ocena: 5
```

### Zadanie 6 — Szukanie ceny w słowniku (5 pkt)

Utwórz słownik:

```python
ceny = {"chleb": 5.50, "mleko": 4.20, "jajka": 10.00}
```

Pobierz nazwę produktu i sprawdź, czy znajduje się w słowniku. Zignoruj przypadkowe spacje na początku i końcu oraz wielkość liter. Dla znalezionego produktu wypisz cenę z dwoma miejscami po przecinku. Dla nieznanego wypisz `Brak produktu w cenniku.`.

**Przykład:**

```text
Podaj produkt: MLEKO
Cena: 4.20 zł
```

### Zadanie 7 — Sinus i cosinus (5 pkt)

Pobierz kąt wyrażony w **stopniach**, oblicz jego sinus i cosinus za pomocą modułu `math`. Pamiętaj o zmianie stopni na radiany. Oba wyniki wypisz z **czterema miejscami po przecinku**.

**Przykład:**

```text
Podaj kąt w stopniach: 60
Sinus: 0.8660
Cosinus: 0.5000
```

### Zadanie 8 — Własna funkcja: mile na kilometry (5 pkt)

Utwórz funkcję `mile_na_km(mile)`, która **zwraca** (przez `return`) wynik przeliczenia mil na kilometry. Przyjmij **1 mila = 1.609344 km**. Poza funkcją pobierz od użytkownika liczbę mil, wywołaj funkcję i wypisz wynik z dokładnością do dwóch miejsc po przecinku.

**Przykład:**

```text
Podaj liczbę mil: 5
Kilometry: 8.05 km
```

### Zadanie 9 — Notatnik tekstowy (5 pkt)

Napisz program, który:

1. Pobiera jedną notatkę (`input()`).
2. Dopisuje ją **w nowej linii** do pliku `notatki.txt` w bieżącym katalogu, nie usuwając istniejących notatek.
3. Odczytuje całą zawartość pliku i wyświetla ją.
4. Używa `with open(...)` oraz `encoding="utf-8"`.

**Przykład przy pierwszym uruchomieniu:**

```text
Wpisz notatkę: Kupić mleko
Zawartość pliku:
Kupić mleko
```

Uruchom program ponownie z inną notatką. Obie muszą pozostać zapisane.

### Zadanie 10 — Suma cen z CSV (5 pkt)

Utwórz plik `produkty.csv` w bieżącym katalogu i wpisz do niego dokładnie takie dane:

```csv
nazwa,cena
zeszyt,4.50
dlugopis,3.00
olowek,2.50
```

Napisz program, który z użyciem **`csv.DictReader`** odczytuje kolumnę `cena`, przelicza tekst na liczby, sumuje ceny i wyświetla wynik z dwoma miejscami po przecinku. Jeżeli pliku nie ma, pokaż zrozumiały komunikat zamiast błędu `traceback`.

**Oczekiwany wynik:**

```text
Suma cen: 10.00 zł
```

---

## Część C — projekt końcowy (30 punktów)

### Dziennik ocen uczniów zapisujący dane do JSON

Stwórz samodzielną aplikację konsolową w pliku `dziennik_ocen.py`. Program powinien pozwalać zarządzać ocenami wielu uczniów i **zachowywać dane pomiędzy uruchomieniami**.

**Format pliku** `oceny.json`:

```json
{
  "Ola": [5, 4, 3],
  "Jan": [4, 6]
}
```

Kluczem jest imię ucznia (`str`), a wartością lista jego ocen (`list`). Każda ocena to **liczba całkowita z zakresu 1–6**.

**Program powinien mieć menu**, które umożliwia:

1. **Dodanie oceny** uczniowi (jeśli nie istnieje, utwórz jego wpis). Odrzuć puste imię, wartości niebędące liczbami całkowitymi oraz oceny spoza zakresu 1–6.
2. **Wyświetlenie ocen wybranego ucznia** z czytelną informacją, gdy uczeń nie istnieje.
3. **Obliczenie średniej ocen** wybranego ucznia do dwóch miejsc po przecinku. Obsłuż brak ucznia oraz pustą listę ocen bez dzielenia przez zero.
4. **Wyświetlenie wszystkich uczniów** i ich ocen.
5. **Usunięcie ucznia**, jeśli istnieje.
6. **Zakończenie działania programu**. Po wykonaniu czynności menu pojawia się ponownie.

**Zapis danych i bezpieczeństwo:**

- Przy pierwszym uruchomieniu, gdy `oceny.json` nie istnieje, rozpocznij od pustego dziennika.
- Po dodaniu oceny lub usunięciu ucznia zapisz aktualne dane do `oceny.json` w formacie JSON.
- Przy kolejnych uruchomieniach program musi wczytać zapisane dane.
- Gdy `oceny.json` istnieje, ale jest **niepoprawnym JSON-em albo ma złą strukturę** (np. listę zamiast słownika lub ocenę `9`), pokaż komunikat i **zakończ program bez nadpisywania istniejącego pliku**.

**Przykładowy scenariusz testowy:**

1. Uruchom program bez pliku `oceny.json`.
2. Dodaj Oli oceny `5`, `4` i `3`.
3. Wyświetl jej oceny i średnią — wynik powinien wynieść `4.00`.
4. Zakończ program i uruchom go ponownie. Oceny Oli muszą pozostać zapisane.
5. Spróbuj dodać ocenę `7` — program powinien ją odrzucić.
6. Usuń Olę i sprawdź, czy po kolejnym uruchomieniu nie ma jej już w dzienniku.
7. Zamień zawartość `oceny.json` na niepoprawną, np. `{to_nie_json`, uruchom program i sprawdź, czy plik pozostał niezmieniony.

### Kryteria oceny projektu

| Kryterium | Maks. pkt |
|---|---:|
| Działające menu, powtarzanie wyboru i zakończenie | 4 |
| Dodawanie ocen i walidacja imienia oraz oceny | 6 |
| Odczyt ocen ucznia i wyświetlanie wszystkich uczniów | 4 |
| Obliczanie średniej i przypadki brzegowe | 4 |
| Usuwanie ucznia | 3 |
| Odczyt i zapis JSON, trwałość po uruchomieniu | 5 |
| Bezpieczne przerwanie pracy przy uszkodzonym/złym formacie JSON | 4 |
| **Razem** | **30** |

---

## Arkusz wyników

| Część | Punkty uzyskane | Maksymalnie |
|---|---:|---:|
| A. Teoria | ........ | 20 |
| B. Zadania | ........ | 50 |
| C. Projekt | ........ | 30 |
| **Wynik końcowy** | **........** | **100** |

**Sugerowana interpretacja wyniku (nie jest oficjalną skalą szkolną):** poniżej 50 pkt — materiał do powtórzenia; 50–69 pkt — opanowanie części podstaw; 70–84 pkt — dobry poziom; 85–100 pkt — bardzo dobre opanowanie podstaw.

### Lista kontrolna przed oddaniem

- [ ] Zapisałem odpowiedzi do wszystkich 20 pytań.
- [ ] Przygotowałem 10 działających programów `.py`.
- [ ] Dodałem plik `produkty.csv` dla zadania 10.
- [ ] Przetestowałem projekt na poprawnych i błędnych danych.
- [ ] Sprawdziłem, czy dane JSON przetrwały ponowne uruchomienie programu.
- [ ] Nie używałem gotowego pliku z rozwiązaniami podczas samodzielnej próby.

*Egzamin zamyka poziom I kursu „Python od zera”.*
