# Python od zera — Lekcja 1

**Poziom:** pierwsze kroki w programowaniu (szkoła średnia)  
**Temat:** czym jest program, wyświetlanie tekstu, zmienne, dane od użytkownika, proste obliczenia i decyzje  
**Cel:** samodzielnie napisać krótki program, który zadaje pytania, liczy i wyświetla odpowiedź.

> Nie musisz wcześniej znać żadnego języka programowania. Czytaj po kolei, uruchamiaj przykłady i zmieniaj je, żeby zobaczyć, co się stanie.

## Plan naszego kursu

1. **Podstawy** — wyświetlanie tekstu, zmienne, liczby, pytania do użytkownika i warunki.
2. **Powtarzanie czynności** — pętle `for` i `while`.
3. **Przechowywanie wielu danych** — listy i słowniki.
4. **Porządkowanie programu** — funkcje, pliki, błędy i moduły.
5. **Większe projekty** — prosty quiz, gra tekstowa, kalkulator i własne aplikacje.

Nie musisz zapamiętać wszystkiego naraz. Najważniejsze jest zrozumienie, **dlaczego** program zachowuje się w określony sposób.

---

## 1. Co to właściwie jest program?

Program to zestaw poleceń dla komputera. Komputer wykonuje je w ustalonej kolejności.

Wyobraź sobie instrukcję przygotowania kanapki: najpierw wyjmij chleb, potem połóż ser, na końcu przykryj drugą kromką. W programowaniu również zapisujemy kolejne kroki — tyle że w języku zrozumiałym dla komputera.

**Python** to język, w którym możemy zapisywać takie polecenia. Pliki z programami zwykle mają końcówkę `.py`, np. `moj_program.py`.

### Przygotowanie

Potrzebujesz zainstalowanego **Pythona 3** oraz edytora tekstu, np. Thonny albo Visual Studio Code. Na początek Thonny jest szczególnie wygodny, ponieważ pozwala napisać kod i uruchomić go jednym przyciskiem.

1. Utwórz nowy plik o nazwie `lekcja_1.py`.
2. Przepisz pierwszy przykład.
3. Uruchom program w edytorze.
4. Sprawdź wynik i spróbuj zmienić wyświetlany napis.

Jeśli pracujesz w terminalu, typowym poleceniem na Linuxie jest `python3 lekcja_1.py`, a na Windowsie `py lekcja_1.py` (zależnie od instalacji).

---

## 2. Pierwsze polecenie: `print()`

Wpisz:

```python
print("Cześć, świecie!")
```

Po uruchomieniu zobaczysz:

```text
Cześć, świecie!
```

Rozłóżmy polecenie na części:

- **`print`** to nazwa gotowej funkcji służącej do wyświetlania informacji.
- **`(` i `)`** to nawiasy, w których podajemy, co ma zostać wyświetlone.
- **`"Cześć, świecie!"`** to tekst. Cudzysłowy pokazują, gdzie tekst się zaczyna i kończy.

Spróbuj kilku poleceń po kolei:

```python
print("Mam na imię Ola")
print("Uczę się Pythona")
print(2 + 3)
```

Wynik:

```text
Mam na imię Ola
Uczę się Pythona
5
```

Zwróć uwagę: `"2 + 3"` w cudzysłowach to zwykły napis, ale `2 + 3` bez cudzysłowów jest działaniem matematycznym.

**Minićwiczenie:** wyświetl trzy osobne linie: swoje imię, ulubiony przedmiot szkolny i wynik działania `7 + 8`.

---

## 3. Zmienne, czyli pudełka na informacje

Często chcemy zapamiętać jakąś informację i wykorzystać ją później. Do tego służy **zmienna**.

```python
imie = "Ola"
wiek = 16

print(imie)
print(wiek)
```

Co tutaj się dzieje?

1. `imie = "Ola"` — zapamiętujemy tekst `Ola` pod nazwą `imie`.
2. `wiek = 16` — zapamiętujemy liczbę `16` pod nazwą `wiek`.
3. `print(imie)` — wyświetlamy wartość zmiennej `imie`, czyli `Ola`.
4. `print(wiek)` — wyświetlamy liczbę `16`.

**Ważne:** znak `=` oznacza tutaj **przypisanie wartości do zmiennej**, a nie pytanie, czy dwie rzeczy są sobie równe.

Możemy też zmienić zawartość zmiennej:

```python
punkty = 10
print(punkty)

punkty = 15
print(punkty)
```

Wynik: najpierw `10`, potem `15`.

### Rodzaje danych

| Przykład | Nazwa typu | Co przechowuje? |
|---|---|---|
| `"Ola"` | `str` | tekst |
| `16` | `int` | liczbę całkowitą |
| `1.75` | `float` | liczbę z częścią ułamkową (z kropką) |
| `True` lub `False` | `bool` | prawdę albo fałsz |

Nie musisz teraz zapamiętywać angielskich nazw typów. Wystarczy rozumieć, że **tekst i liczba to nie to samo**.

### Komentarze

```python
# To jest komentarz: notatka dla osoby czytającej kod.
punkty = 10  # Początkowa liczba punktów
print(punkty)
```

Python nie wykonuje tekstu znajdującego się w komentarzu, czyli po znaku `#`.

---

## 4. Program zadaje pytania: `input()`

Do tej pory program tylko wyświetlał informacje. Teraz nauczymy go zadawać pytania.

```python
imie = input("Jak masz na imię? ")
print("Cześć, " + imie + "!")
```

Przykładowe uruchomienie:

```text
Jak masz na imię? Kasia
Cześć, Kasia!
```

Jak działa program?

1. `input("Jak masz na imię? ")` wyświetla pytanie.
2. Program czeka, aż wpiszesz odpowiedź i naciśniesz **Enter**.
3. Wpisany tekst zostaje zapisany w zmiennej `imie`.
4. `print(...)` wyświetla powitanie.

Znak `+` pomiędzy tekstami łączy je w jeden napis. Na przykład `"Cześć, " + "Kasia"` da `"Cześć, Kasia"`.

**Minićwiczenie:** zapytaj użytkownika o ulubiony kolor i wyświetl zdanie: `Twój ulubiony kolor to zielony` (z odpowiednim kolorem wpisanym przez użytkownika).

---

## 5. Dlaczego czasami potrzebujemy `int()`?

Sprawdź ten przykład:

```python
liczba = input("Podaj liczbę: ")
print(liczba + liczba)
```

Gdy wpiszesz `5`, wynikiem będzie `55`, a nie `10`.

**Dlaczego?** `input()` zawsze oddaje wpisaną odpowiedź jako **tekst**. Dlatego komputer połączył dwa napisy `"5"` i `"5"`.

Jeżeli chcemy liczyć, musimy zamienić tekst na liczbę. Do liczb całkowitych służy `int()`:

```python
liczba = int(input("Podaj liczbę: "))
print(liczba + liczba)
```

Teraz po wpisaniu `5` otrzymamy `10`.

Czytamy tę pierwszą linię od środka:

1. `input(...)` — pobierz odpowiedź.
2. `int(...)` — spróbuj zamienić odpowiedź na liczbę całkowitą.
3. `liczba = ...` — zapamiętaj wynik.

> Jeśli wpiszesz zamiast liczby np. `kot`, Python zgłosi błąd. To normalne: na razie zakładamy, że użytkownik podaje poprawną liczbę. Obsługi błędnych danych nauczymy się później.

### Prosty kalkulator

```python
a = int(input("Podaj pierwszą liczbę: "))
b = int(input("Podaj drugą liczbę: "))

suma = a + b
print(suma)
```

Jeśli wpiszesz `7` i `4`, program wyświetli `11`.

Przydatne znaki działań:

| Znak | Działanie | Przykład | Wynik |
|---|---|---|---|
| `+` | dodawanie | `7 + 4` | `11` |
| `-` | odejmowanie | `7 - 4` | `3` |
| `*` | mnożenie | `7 * 4` | `28` |
| `/` | dzielenie | `8 / 4` | `2.0` |

---

## 6. Ładne wyświetlanie wyników: f-string

Nie musimy wyświetlać samych liczb. Możemy umieścić je wewnątrz zdania.

```python
imie = "Kasia"
punkty = 12

print(f"{imie} zdobyła {punkty} punktów.")
```

Wynik:

```text
Kasia zdobyła 12 punktów.
```

Co oznaczają nowe elementy?

- Litera **`f`** przed cudzysłowem mówi Pythonowi, że wewnątrz tekstu chcemy wstawiać wartości.
- **`{imie}`** oznacza: wstaw tutaj wartość zmiennej `imie`.
- **`{punkty}`** oznacza: wstaw tutaj liczbę punktów.

Tak zapisany tekst nazywamy **f-stringiem**. To wygodny sposób na tworzenie komunikatów.

---

## 7. Program podejmuje decyzje: `if` i `else`

Czasami program powinien zachować się inaczej w zależności od odpowiedzi użytkownika.

```python
wiek = int(input("Ile masz lat? "))

if wiek >= 18:
    print("Masz co najmniej 18 lat.")
else:
    print("Masz mniej niż 18 lat.")
```

Wyjaśnienie krok po kroku:

1. Pytamy o wiek i zamieniamy odpowiedź na liczbę.
2. `if` oznacza **jeżeli**.
3. `wiek >= 18` sprawdza, czy wiek jest **większy lub równy** 18.
4. Jeśli odpowiedź brzmi **tak**, wykonuje się pierwsze `print()`.
5. `else` oznacza **w przeciwnym razie**. Jeśli warunek nie jest spełniony, wykonuje się drugie `print()`.

### Dlaczego wcięcia są ważne?

Zwróć uwagę na cztery spacje przed `print()`:

```python
if wiek >= 18:
    print("Masz co najmniej 18 lat.")
```

Wcięcie pokazuje, że polecenie należy do warunku. Jeśli zapomnisz o wcięciu, program może zgłosić błąd. Dwukropek `:` oznacza początek części programu wykonywanej po spełnieniu warunku.

### Inne znaki porównania

| Znak | Pytanie |
|---|---|
| `>` | czy większe? |
| `<` | czy mniejsze? |
| `>=` | czy większe lub równe? |
| `<=` | czy mniejsze lub równe? |
| `==` | czy równe? |
| `!=` | czy różne? |

Uwaga na `=` i `==`: pierwszy znak przypisuje wartość do zmiennej, a drugi porównuje dwie wartości.

---

## 8. Zadanie główne — mój pierwszy samodzielny program

Napisz program, który:

1. Pyta o imię.
2. Pyta o pierwszą liczbę całkowitą.
3. Pyta o drugą liczbę całkowitą.
4. Dodaje liczby.
5. Wyświetla zdanie z imieniem i wynikiem.

**Przykład działania:**

```text
Jak masz na imię? Ola
Podaj pierwszą liczbę: 7
Podaj drugą liczbę: 8
Ola, suma Twoich liczb wynosi 15.
```

**Wskazówka:** przydadzą Ci się `input()`, `int()`, znak `+`, `print()` i f-string.

Zacznij od tego fragmentu i dopisz pozostałe linie:

```python
imie = input("Jak masz na imię? ")

# Tutaj zapytaj o dwie liczby.
# Tutaj oblicz sumę.
# Tutaj wyświetl wynik.
```

### Dodatkowe zadanie

Rozbuduj program tak, by oprócz sumy wyświetlał również **różnicę** i **iloczyn** podanych liczb.

### Sprawdzenie swojej wiedzy

Zastanów się przed zajrzeniem do odpowiedzi:

1. Co robi `print()`?
2. Do czego służy zmienna?
3. Dlaczego do dodawania liczb wczytanych z klawiatury używamy `int()`?
4. Czym się różni `=` od `==`?
5. Co oznaczają wcięte linie pod `if`?

---

## 9. Rozwiązanie zadania głównego

**Najpierw spróbuj samodzielnie.** Poniżej znajduje się rozwiązanie do porównania.

```python
imie = input("Jak masz na imię? ")
pierwsza = int(input("Podaj pierwszą liczbę: "))
druga = int(input("Podaj drugą liczbę: "))

suma = pierwsza + druga

print(f"{imie}, suma Twoich liczb wynosi {suma}.")
```

Prześledź program od góry do dołu: pobieramy trzy odpowiedzi, wykonujemy jedno działanie, a na końcu wyświetlamy zdanie.

### Odpowiedzi do pytań

1. `print()` wyświetla informację na ekranie.
2. Zmienna przechowuje wartość, którą można później wykorzystać.
3. Bo `input()` zwraca tekst, a `int()` zamienia poprawny zapis liczby całkowitej na liczbę.
4. `=` przypisuje wartość, a `==` sprawdza równość.
5. Są to polecenia należące do danego warunku.

---

## Co potrafisz po tej lekcji?

Po przećwiczeniu przykładów umiesz już wyświetlać tekst, zapisywać wartości w zmiennych, pobierać odpowiedzi użytkownika, zamieniać tekst na liczbę, wykonywać proste działania i podejmować decyzje przy pomocy `if` i `else`.

**Następna lekcja:** więcej ćwiczeń z warunkami, `elif` i pierwsze proste programy decyzyjne, np. sprawdzanie oceny szkolnej.
