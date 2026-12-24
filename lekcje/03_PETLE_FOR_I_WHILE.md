# Python od zera — Lekcja 3

**Poziom:** szkoła średnia, nauka od podstaw  
**Temat:** pętle `for` i `while` — jak wielokrotnie wykonywać polecenia  
**Czas:** około 60–90 minut (razem z ćwiczeniami)  
**Potrzebujesz:** Pythona 3 oraz edytora, np. Thonny lub Visual Studio Code.

> **Jak pracować z lekcją?** Przepisuj krótkie programy do osobnych plików `.py`, uruchamiaj je, a potem zmieniaj wartości. Jeśli coś nie działa, przeczytaj komunikat o błędzie i porównaj swój kod z przykładem. Rozwiązania ćwiczeń są dopiero pod koniec materiału.

## Czego nauczysz się w tej lekcji?

Po zakończeniu lekcji będziesz umieć:

- wyjaśnić, czym jest **pętla** i dlaczego jej używamy;
- powtarzać polecenia za pomocą `for`;
- korzystać z `range()` i rozumieć, dlaczego ostatnia liczba nie jest uwzględniana;
- powtarzać polecenia za pomocą `while`;
- zliczać wykonane powtórzenia i sumować liczby;
- łączyć pętle z instrukcjami `if`;
- zatrzymywać pętlę za pomocą `break`;
- unikać najczęstszych błędów, w tym pętli nieskończonych;
- napisać prostą grę w zgadywanie liczby.

---

## 1. Przypomnienie z poprzednich lekcji

Znasz już zmienne, `input()`, `print()` i warunki `if` / `else`.

```python
liczba = int(input("Podaj liczbę: "))

if liczba > 0:
    print("Liczba jest dodatnia.")
else:
    print("Liczba nie jest dodatnia.")
```

Ten program sprawdza **jedną** wpisaną liczbę i kończy działanie.

Ale co zrobić, jeśli chcesz sprawdzić 10 liczb? Możesz wielokrotnie przepisać ten sam kod, lecz będzie on niepotrzebnie długi. Właśnie wtedy przydają się **pętle**.

---

## 2. Co to jest pętla?

**Pętla** to sposób na wykonanie wybranego fragmentu programu wiele razy.

Wyobraź sobie nauczyciela mówiącego: „Napisz pięć razy zdanie: Uczę się Pythona”. Można zapisać pięć osobnych poleceń:

```python
print("Uczę się Pythona")
print("Uczę się Pythona")
print("Uczę się Pythona")
print("Uczę się Pythona")
print("Uczę się Pythona")
```

Ale programista może zapisać to krócej:

```python
for numer in range(5):
    print("Uczę się Pythona")
```

**Wynik:**

```text
Uczę się Pythona
Uczę się Pythona
Uczę się Pythona
Uczę się Pythona
Uczę się Pythona
```

W obu przypadkach rezultat jest taki sam. Drugi program jest jednak krótszy i łatwiej zmienić liczbę powtórzeń.

W Pythonie na początku poznasz dwa rodzaje pętli:

| Pętla | Kiedy się przydaje? |
|---|---|
| `for` | Gdy chcesz przejść po określonym zestawie wartości, np. liczbach od 1 do 10. |
| `while` | Gdy chcesz powtarzać polecenia **tak długo, jak** pewien warunek jest prawdziwy. |

---

## 3. Pierwsza pętla `for`

Przyjrzyj się uważnie programowi:

```python
for numer in range(5):
    print(numer)
```

**Wynik:**

```text
0
1
2
3
4
```

Dlaczego pojawiły się liczby od 0 do 4, a nie od 1 do 5?

### Wyjaśnienie krok po kroku

1. `for` rozpoczyna pętlę.
2. `numer` to zmienna, która w kolejnych powtórzeniach przechowuje kolejną wartość.
3. `in` oznacza tutaj, że pobieramy wartości z tego, co znajduje się po prawej stronie.
4. `range(5)` dostarcza liczby **0, 1, 2, 3, 4**.
5. Dwukropek `:` rozpoczyna blok poleceń pętli.
6. Wcięte `print(numer)` wykona się dla każdej z tych wartości.

**Ważne:** `range(5)` oznacza pięć liczb, zaczynając od zera. Wartość `5` jest granicą, której nie uwzględniamy.

### Co dzieje się podczas działania?

| Powtórzenie | Wartość `numer` | Co pokazuje `print()`? |
|---|---:|---:|
| Pierwsze | 0 | 0 |
| Drugie | 1 | 1 |
| Trzecie | 2 | 2 |
| Czwarte | 3 | 3 |
| Piąte | 4 | 4 |

Po piątym powtórzeniu pętla kończy się, bo skończyły się liczby dostarczone przez `range(5)`.

### Mały eksperyment

Uruchom taki kod:

```python
for numer in range(3):
    print("Powtórzenie:", numer)

print("Koniec programu")
```

**Wynik:**

```text
Powtórzenie: 0
Powtórzenie: 1
Powtórzenie: 2
Koniec programu
```

Zwróć uwagę na wcięcia. Ostatni `print()` **nie** znajduje się wewnątrz pętli, dlatego wykona się tylko raz — po zakończeniu wszystkich powtórzeń.

---

## 4. Funkcja `range()` — wybieranie liczb

`range()` pozwala określić, jakie liczby zostaną wykorzystane w pętli.

### A. Jedna liczba: `range(koniec)`

```python
for liczba in range(4):
    print(liczba)
```

Wypisze: `0`, `1`, `2`, `3`.

### B. Dwie liczby: `range(start, koniec)`

```python
for liczba in range(1, 6):
    print(liczba)
```

Wypisze: `1`, `2`, `3`, `4`, `5`.

Wartość początkowa (`1`) jest uwzględniana. Wartość końcowa (`6`) **nie** jest uwzględniana.

### C. Trzy liczby: `range(start, koniec, krok)`

```python
for liczba in range(2, 11, 2):
    print(liczba)
```

Wypisze: `2`, `4`, `6`, `8`, `10`.

Trzecia wartość to **krok**, czyli informacja, o ile zmienia się liczba przy kolejnym powtórzeniu.

### D. Odliczanie w dół

```python
for liczba in range(5, 0, -1):
    print(liczba)

print("START!")
```

**Wynik:**

```text
5
4
3
2
1
START!
```

Krok `-1` oznacza, że w każdym powtórzeniu zmniejszamy liczbę o jeden. `0` jest granicą wyłączoną, dlatego nie pojawia się na ekranie.

### Tabela do zapamiętania

| Zapis | Otrzymane liczby |
|---|---|
| `range(3)` | `0, 1, 2` |
| `range(1, 4)` | `1, 2, 3` |
| `range(1, 8, 2)` | `1, 3, 5, 7` |
| `range(6, 1, -2)` | `6, 4, 2` |
| `range(0)` | Brak liczb — pętla nie wykona się ani razu. |

**Minićwiczenie 1:** bez uruchamiania programu zapisz, co wypisze ta pętla:

```python
for liczba in range(3, 10, 3):
    print(liczba)
```

Następnie uruchom kod i sprawdź odpowiedź.

---

## 5. Pętla `for` i instrukcja `if`

Pętla może współpracować z warunkami, które poznałeś na poprzedniej lekcji.

Przykład: chcemy wypisać liczby parzyste od 1 do 10.

```python
for liczba in range(1, 11):
    if liczba % 2 == 0:
        print(liczba)
```

**Wynik:**

```text
2
4
6
8
10
```

### Dlaczego to działa?

- `range(1, 11)` dostarcza liczby od 1 do 10.
- `%` oblicza resztę z dzielenia.
- `liczba % 2 == 0` sprawdza, czy liczba dzieli się przez 2 bez reszty.
- `print(liczba)` działa tylko wtedy, gdy warunek jest spełniony.

Warto przyjrzeć się **dwóm poziomom wcięcia**:

```text
for ...:             ← początek pętli
    if ...:          ← warunek wewnątrz pętli
        print(...)   ← polecenie wewnątrz warunku
```

Nie musisz wpisywać spacji ręcznie za każdym razem. Większość edytorów automatycznie dodaje odpowiednie wcięcie po dwukropku.

**Minićwiczenie 2:** zmień warunek tak, aby program wypisał tylko liczby **nieparzyste** od 1 do 10.

---

## 6. Liczenie sumy w pętli

Do tej pory pętla tylko coś wyświetlała. Możemy jednak użyć jej również do liczenia.

Chcemy obliczyć: **1 + 2 + 3 + 4 + 5**.

```python
suma = 0

for liczba in range(1, 6):
    suma = suma + liczba

print(f"Suma wynosi {suma}")
```

**Wynik:**

```text
Suma wynosi 15
```

### Wyjaśnienie linijka po linijce

1. `suma = 0` — na początku niczego jeszcze nie dodaliśmy.
2. `for liczba in range(1, 6):` — pętla przechodzi przez liczby 1, 2, 3, 4 i 5.
3. `suma = suma + liczba` — do dotychczasowej sumy dodajemy następną liczbę.
4. `print(...)` — po zakończeniu pętli wyświetlamy wynik.

### Jak zmienia się zmienna `suma`?

| `liczba` | `suma` przed dodaniem | `suma` po dodaniu |
|---:|---:|---:|
| 1 | 0 | 1 |
| 2 | 1 | 3 |
| 3 | 3 | 6 |
| 4 | 6 | 10 |
| 5 | 10 | 15 |

Zmienną, która zbiera kolejne wartości, nazywamy czasem **akumulatorem**. W tym przykładzie akumulatorem jest `suma`.

Ten sam zapis można skrócić:

```python
suma = 0

for liczba in range(1, 6):
    suma += liczba

print(suma)
```

`+=` oznacza: „dodaj wartość po prawej stronie do wartości przechowywanej w zmiennej”.

| Dłuższy zapis | Krótszy zapis | Znaczenie |
|---|---|---|
| `wynik = wynik + 1` | `wynik += 1` | Zwiększ `wynik` o 1. |
| `wynik = wynik + 5` | `wynik += 5` | Zwiększ `wynik` o 5. |
| `wynik = wynik - 1` | `wynik -= 1` | Zmniejsz `wynik` o 1. |

---

## 7. Pętla `while` — powtarzanie, dopóki warunek jest prawdziwy

Teraz poznajemy drugi rodzaj pętli.

Słowo **while** można przetłumaczyć jako „dopóki”.

Przykład:

```python
licznik = 1

while licznik <= 5:
    print(licznik)
    licznik += 1

print("Gotowe!")
```

**Wynik:**

```text
1
2
3
4
5
Gotowe!
```

### Co robi każda linia?

1. `licznik = 1` — ustawiamy pierwszą liczbę.
2. `while licznik <= 5:` — sprawdzamy, czy licznik jest mniejszy lub równy 5.
3. Jeśli warunek jest prawdziwy, wykonujemy wcięte polecenia.
4. `print(licznik)` — wyświetlamy wartość licznika.
5. `licznik += 1` — zwiększamy licznik o 1.
6. Program wraca do warunku `while` i ponownie go sprawdza.
7. Gdy licznik osiąga 6, warunek `6 <= 5` jest fałszywy, więc pętla się kończy.
8. Wykonuje się `print("Gotowe!")`.

### Przebieg pętli `while`

```text
Ustaw licznik = 1
       │
       ▼
Czy licznik <= 5? ── NIE ──> Koniec pętli
       │
      TAK
       │
       ▼
Wyświetl licznik
Zwiększ licznik o 1
       │
       └──────────────> Wróć do sprawdzania warunku
```

### Ważna różnica

W `for` często korzystamy z przygotowanego zestawu liczb (`range()`). W `while` sami określamy warunek i pilnujemy, aby jego wartość mogła się zmieniać.

| `for` | `while` |
|---|---|
| Dobre do przechodzenia po liczbach z `range()`. | Dobre do powtarzania czynności, dopóki warunek jest prawdziwy. |
| Kolejne wartości pobiera z podanego zestawu. | Warunek sprawdzany jest przed każdym powtórzeniem. |
| Zwykle wygodniejsze do wypisania 10 liczb. | Zwykle wygodniejsze do proszenia o poprawną odpowiedź. |

---

## 8. Uwaga na pętlę nieskończoną!

Spójrz na poniższy **błędny przykład**. Nie uruchamiaj go bez potrzeby:

```text
licznik = 1

while licznik <= 5:
    print(licznik)
```

Dlaczego program się nie kończy?

Ponieważ `licznik` cały czas wynosi 1. Warunek `1 <= 5` jest zawsze prawdziwy, a `print()` wyświetla wciąż tę samą liczbę.

**Poprawka:** dodaj zmianę wartości licznika:

```python
licznik = 1

while licznik <= 5:
    print(licznik)
    licznik += 1
```

Pętla może działać bez końca również wtedy, gdy popełnisz błąd w warunku lub nie zmienisz odpowiedniej zmiennej.

**Jak przerwać źle działający program?** W terminalu zwykle użyj `Ctrl+C`. W edytorze możesz skorzystać z przycisku zatrzymywania uruchomionego programu.

---

## 9. Pętla `while` z pytaniem do użytkownika

Nie zawsze wiemy z góry, ile razy trzeba coś powtórzyć.

Wyobraź sobie program, który pyta o hasło i kończy dopiero wtedy, gdy użytkownik poda poprawne.

```python
haslo = "python123"

odpowiedz = input("Podaj hasło: ")

while odpowiedz != haslo:
    print("Niepoprawne hasło. Spróbuj ponownie.")
    odpowiedz = input("Podaj hasło: ")

print("Hasło poprawne. Witamy!")
```

**Przykładowe działanie:**

```text
Podaj hasło: kot
Niepoprawne hasło. Spróbuj ponownie.
Podaj hasło: python
Niepoprawne hasło. Spróbuj ponownie.
Podaj hasło: python123
Hasło poprawne. Witamy!
```

### Jak to działa?

- `haslo = "python123"` — zapisujemy oczekiwany tekst.
- `odpowiedz = input(...)` — użytkownik podaje pierwszą odpowiedź.
- `odpowiedz != haslo` — sprawdzamy, czy odpowiedź jest inna niż hasło.
- Dopóki odpowiedź jest błędna, program pyta ponownie.
- Po wpisaniu poprawnego hasła warunek staje się fałszywy i program przechodzi dalej.

**Uwaga:** to tylko ćwiczenie z pętli, a nie prawdziwy system logowania. Nie przechowuj rzeczywistych haseł w kodzie programu.

---

## 10. Zatrzymanie pętli za pomocą `break`

Czasem chcemy przerwać pętlę **od razu**, nie czekając na kolejne sprawdzenie warunku.

Do tego służy instrukcja `break`.

```python
while True:
    odpowiedz = input("Wpisz KONIEC, aby wyjść: ")

    if odpowiedz == "KONIEC":
        break

    print("Program nadal działa.")

print("Do widzenia!")
```

`True` to wartość logiczna oznaczająca prawdę. Pętla `while True` będzie się powtarzać, dopóki jej nie przerwiemy, na przykład właśnie przez `break`.

**Przykładowe działanie:**

```text
Wpisz KONIEC, aby wyjść: hej
Program nadal działa.
Wpisz KONIEC, aby wyjść: KONIEC
Do widzenia!
```

Co ważne, `break` zatrzymuje **najbliższą otaczającą pętlę**. Nie kończy automatycznie całego programu — dlatego po pętli wyświetla się „Do widzenia!”.

### Dodatkowo: `continue`

`continue` nie zatrzymuje całej pętli. Pomija pozostałe polecenia **w bieżącym powtórzeniu** i przechodzi do następnego.

```python
for liczba in range(1, 6):
    if liczba == 3:
        continue

    print(liczba)
```

Wynik: `1`, `2`, `4`, `5`. Liczba `3` zostaje pominięta.

Na początku używaj `break` i `continue` tylko wtedy, gdy rzeczywiście ułatwiają zapis programu.

---

## 11. Pierwszy większy projekt — gra „Zgadnij liczbę”

Zbudujemy prostą grę. Komputer ma zapamiętaną liczbę 7. Gracz wpisuje swoje propozycje, aż trafi.

**Plik:** `zgadnij_liczbe.py`

```python
tajna_liczba = 7
liczba_prob = 0

while True:
    strzal = int(input("Zgadnij liczbę od 1 do 10: "))
    liczba_prob += 1

    if strzal == tajna_liczba:
        print("Brawo! Zgadłeś!")
        break
    elif strzal < tajna_liczba:
        print("Za mało! Spróbuj jeszcze raz.")
    else:
        print("Za dużo! Spróbuj jeszcze raz.")

print(f"Liczba prób: {liczba_prob}")
```

**Przykładowa rozgrywka:**

```text
Zgadnij liczbę od 1 do 10: 4
Za mało! Spróbuj jeszcze raz.
Zgadnij liczbę od 1 do 10: 9
Za dużo! Spróbuj jeszcze raz.
Zgadnij liczbę od 1 do 10: 7
Brawo! Zgadłeś!
Liczba prób: 3
```

### Analiza programu

**Krok 1.** `tajna_liczba = 7` ustawia liczbę, którą trzeba odgadnąć.

**Krok 2.** `liczba_prob = 0` przygotowuje licznik prób. Na początku gracz jeszcze nie zgadywał.

**Krok 3.** `while True:` rozpoczyna pętlę. Nie wiemy, po ilu próbach gracz wygra.

**Krok 4.** `int(input(...))` pobiera odpowiedź i zamienia ją na liczbę całkowitą.

**Krok 5.** `liczba_prob += 1` zwiększa licznik po każdym strzale.

**Krok 6.** `if`, `elif` i `else` sprawdzają, czy strzał jest poprawny, za mały, czy za duży.

**Krok 7.** Po trafieniu `break` kończy pętlę. Następnie wyświetlamy liczbę prób.

**Pamiętaj:** wpisanie liter zamiast liczby spowoduje błąd `ValueError`. Obsługi takich błędów nauczymy się w dalszej części kursu. Na razie wpisuj liczby całkowite.

**Eksperyment:** zmień `tajna_liczba` na `3` i sprawdź, czy program nadal działa poprawnie.

---

## 12. Typowe błędy początkujących

### Błąd 1. Zły koniec w `range()`

```python
for liczba in range(1, 5):
    print(liczba)
```

To wypisze `1, 2, 3, 4`, **bez 5**. Aby otrzymać także 5, wpisz `range(1, 6)`.

### Błąd 2. Złe wcięcie

**Niepoprawnie (przykład zapisany jako tekst):**

```text
for liczba in range(3):
print(liczba)
```

**Poprawnie:**

```python
for liczba in range(3):
    print(liczba)
```

Wcięcie jest częścią składni Pythona. Polecenia wewnątrz pętli powinny znajdować się na tym samym poziomie wcięcia — zwykle czterech spacji.

### Błąd 3. Brak zmiany licznika w `while`

Jeśli warunek nigdy nie stanie się fałszywy, pętla może działać bez końca. Sprawdź, czy w jej środku zmieniasz odpowiednią wartość, albo czy masz sensowny sposób zakończenia przez `break`.

### Błąd 4. Mylenie `=` i `==`

- `=` przypisuje wartość, np. `licznik = 1`.
- `==` porównuje wartości, np. `licznik == 1`.

### Błąd 5. Wyświetlenie wyniku za wcześnie

```python
suma = 0

for liczba in range(1, 4):
    suma += liczba
    print(suma)
```

Ten kod pokazuje **sumę po każdym powtórzeniu**: `1`, `3`, `6`.

Jeżeli chcesz zobaczyć **tylko wynik końcowy**, przesuń `print()` poza pętlę:

```python
suma = 0

for liczba in range(1, 4):
    suma += liczba

print(suma)
```

Wówczas zobaczysz tylko `6`.

---

## 13. Zadania do samodzielnego wykonania

**Zasada:** przed sprawdzeniem rozwiązań spróbuj napisać cały program. Możesz wracać do przykładów, ale najlepiej nie kopiuj gotowego rozwiązania.

### Zadanie 1 — Od 1 do 10 (łatwe)

Napisz program, który za pomocą pętli `for` wypisuje liczby od **1 do 10** w osobnych liniach.

**Podpowiedź:** pamiętaj, że drugi argument `range()` nie jest uwzględniany.

### Zadanie 2 — Tabliczka mnożenia (łatwe)

Zapytaj użytkownika o liczbę całkowitą. Następnie wypisz wyniki jej mnożenia przez liczby od 1 do 10.

Przykładowo, dla liczby `3`:

```text
3 x 1 = 3
3 x 2 = 6
3 x 3 = 9
...
3 x 10 = 30
```

**Podpowiedź:** użyj `input()`, `int()`, `for` i f-stringa.

### Zadanie 3 — Suma liczb (średnie)

Zapytaj użytkownika o dodatnią liczbę całkowitą `n`. Oblicz sumę wszystkich liczb od **1 do n**.

Dla `n = 5` wynik to `15`, ponieważ `1 + 2 + 3 + 4 + 5 = 15`.

Dla `n = 0` lub liczby ujemnej wyświetl komunikat: `Podaj liczbę dodatnią.`

**Podpowiedź:** przyda się zmienna `suma = 0`.

### Zadanie 4 — Liczby parzyste (średnie)

Za pomocą pętli `for` i warunku `if` wypisz wszystkie liczby parzyste od **1 do 20**.

**Podpowiedź:** sprawdź, czy `liczba % 2 == 0`.

### Zadanie 5 — Hasło (średnie)

Napisz program, który pyta o hasło tak długo, aż użytkownik wpisze dokładnie `sekret`.

Jeśli hasło jest złe, wyświetl `Spróbuj ponownie.`. Po podaniu poprawnego wyświetl `Dostęp przyznany.`.

**Podpowiedź:** użyj pętli `while`.

### Zadanie 6 — Skarbonka (średnie)

Masz pustą skarbonkę. Codziennie odkładasz **5 zł**. Napisz program, który pyta, ile złotych chcesz uzbierać, a potem oblicza, po ilu dniach suma w skarbonce będzie **co najmniej** równa podanej kwocie.

Dla celu `12 zł` wynik wynosi `3 dni`, bo po trzech dniach masz `15 zł`.

Dla celu `0 zł` lub kwoty ujemnej wyświetl `Podaj cel większy od zera.`.

**Podpowiedź:** zacznij od `skarbonka = 0` i `dni = 0`, następnie wykorzystaj `while`.

### Zadanie dodatkowe — Zgadywanie z limitem prób (trudniejsze)

Rozbuduj grę z rozdziału 11:

1. Ustaw `tajna_liczba = 7`.
2. Daj graczowi najwyżej **3 próby**.
3. Po trafieniu wyświetl gratulacje.
4. Po wykorzystaniu trzech prób bez trafienia wyświetl `Koniec prób. Tajna liczba to 7.`
5. Gra nie powinna pytać o czwartą próbę.

**Podpowiedź:** możesz użyć `while liczba_prob < 3:` oraz zmiennej zapisującej, czy gracz wygrał.

---

## 14. Rozwiązania zadań — zajrzyj po samodzielnej próbie

<details>
<summary><strong>Otwórz rozwiązania zadań 1–6 i zadania dodatkowego</strong></summary>

### Rozwiązanie zadania 1

```python
for liczba in range(1, 11):
    print(liczba)
```

`range(1, 11)` dostarcza liczby od 1 do 10. `print()` znajduje się wewnątrz pętli, więc pokazuje każdą z nich osobno.

### Rozwiązanie zadania 2

```python
liczba = int(input("Podaj liczbę: "))

for mnoznik in range(1, 11):
    wynik = liczba * mnoznik
    print(f"{liczba} x {mnoznik} = {wynik}")
```

Zmienna `mnoznik` przechodzi przez wartości 1–10. W każdym powtórzeniu program liczy nowe mnożenie i pokazuje jego wynik.

### Rozwiązanie zadania 3

```python
n = int(input("Podaj dodatnią liczbę całkowitą: "))

if n <= 0:
    print("Podaj liczbę dodatnią.")
else:
    suma = 0

    for liczba in range(1, n + 1):
        suma += liczba

    print(f"Suma liczb od 1 do {n} wynosi {suma}.")
```

`n + 1` w `range()` jest potrzebne, bo koniec zakresu jest wyłączony. Warunek na początku zapobiega obliczaniu sumy dla niedodatniego `n`.

### Rozwiązanie zadania 4

```python
for liczba in range(1, 21):
    if liczba % 2 == 0:
        print(liczba)
```

Program sprawdza po kolei liczby od 1 do 20, a następnie wyświetla tylko te, które dają resztę `0` z dzielenia przez 2.

### Rozwiązanie zadania 5

```python
haslo = input("Podaj hasło: ")

while haslo != "sekret":
    print("Spróbuj ponownie.")
    haslo = input("Podaj hasło: ")

print("Dostęp przyznany.")
```

Warunek oznacza: „dopóki wpisane hasło jest różne od `sekret`, pytaj dalej”. Po wpisaniu prawidłowego hasła pętla kończy się.

### Rozwiązanie zadania 6

```python
cel = int(input("Ile złotych chcesz uzbierać? "))

if cel <= 0:
    print("Podaj cel większy od zera.")
else:
    skarbonka = 0
    dni = 0

    while skarbonka < cel:
        skarbonka += 5
        dni += 1

    print(f"Potrzebujesz {dni} dni.")
    print(f"Po tym czasie uzbierasz {skarbonka} zł.")
```

Każde powtórzenie pętli oznacza jeden dzień. Dodajemy 5 zł do skarbonki i 1 do licznika dni. Pętla kończy się, gdy mamy co najmniej tyle pieniędzy, ile wynosi cel.

### Rozwiązanie zadania dodatkowego

```python
tajna_liczba = 7
liczba_prob = 0
wygrana = False

while liczba_prob < 3:
    strzal = int(input("Zgadnij liczbę od 1 do 10: "))
    liczba_prob += 1

    if strzal == tajna_liczba:
        print("Brawo! Zgadłeś!")
        wygrana = True
        break
    elif strzal < tajna_liczba:
        print("Za mało!")
    else:
        print("Za dużo!")

if not wygrana:
    print(f"Koniec prób. Tajna liczba to {tajna_liczba}.")
```

Warunek `liczba_prob < 3` nie pozwala na wykonanie czwartej próby. Zmienna `wygrana` zapamiętuje, czy gracz trafił. Dzięki `if not wygrana:` komunikat o przegranej pokazuje się tylko wtedy, gdy gracz nie wygrał.

</details>

---

## 15. Sprawdź, co zapamiętałeś

Odpowiedz bez uruchamiania programów. Potem sprawdź odpowiedzi.

1. Co oznacza słowo „pętla” w programowaniu?
2. Jakie liczby zwróci `range(4)` podczas przechodzenia pętlą `for`?
3. Czy `range(2, 7)` uwzględnia liczbę 7?
4. Ile razy wykona się `print()` w pętli `for x in range(3):`?
5. Co oznacza `licznik += 1`?
6. Kiedy pętla `while` przestaje się wykonywać?
7. Dlaczego pętla `while licznik < 5` może działać bez końca?
8. Czym różni się `break` od `continue`?
9. Co wypisze następujący kod?

   ```python
   suma = 0
   for liczba in range(1, 4):
       suma += liczba
   print(suma)
   ```

10. Ile powtórzeń wykona poniższa pętla?

    ```python
    for liczba in range(10, 3, -2):
        print(liczba)
    ```

<details>
<summary><strong>Odpowiedzi do pytań kontrolnych</strong></summary>

1. Powtarzanie wybranych poleceń.
2. `0, 1, 2, 3`.
3. Nie. Poda liczby `2, 3, 4, 5, 6`.
4. Trzy razy.
5. Zwiększ wartość zmiennej `licznik` o 1.
6. Gdy jej warunek stanie się fałszywy albo zostanie przerwana, np. przez `break`.
7. Jeśli wartość `licznik` nie zmienia się w sposób umożliwiający zakończenie pętli.
8. `break` wychodzi z pętli, a `continue` pomija resztę bieżącego powtórzenia.
9. `6`, ponieważ `1 + 2 + 3 = 6`.
10. Cztery powtórzenia — dla liczb `10, 8, 6, 4`.

</details>

---

## 16. Podsumowanie

W tej lekcji poznałeś:

- `for` — pętlę przydatną do przechodzenia po kolejnych wartościach;
- `range()` — sposób na przygotowanie zakresu liczb z wyłączonym końcem;
- `while` — pętlę wykonywaną tak długo, jak warunek jest prawdziwy;
- `+=` i `-=` — skrócony zapis zmiany wartości zmiennej;
- `break` — natychmiastowe zakończenie pętli;
- `continue` — przejście do następnego powtórzenia;
- sumowanie wartości, zliczanie prób i łączenie pętli z warunkami.

**Zadanie na koniec:** bez zaglądania do przykładów napisz program, który prosi o liczbę `n` i wyświetla odliczanie od `n` do `1`, po czym wypisuje `START!`. Dla `n <= 0` powinien wyświetlić komunikat `Podaj liczbę dodatnią.`.

**Następna lekcja (4):** napisy i listy — jak przechowywać wiele wartości, sprawdzać długość tekstu i pracować z grupami danych.
