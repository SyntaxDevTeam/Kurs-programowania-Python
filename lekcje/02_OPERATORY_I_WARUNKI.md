# Python od zera — Lekcja 2

**Poziom:** szkoła średnia, nauka od podstaw  
**Temat:** działania na liczbach, porównywanie wartości i podejmowanie decyzji  
**Czas:** około 45–70 minut (z ćwiczeniami)  
**Potrzebujesz:** Pythona 3 i dowolnego edytora, np. Thonny lub Visual Studio Code.

> **Najważniejsza zasada:** nie przepisuj przykładów bez zastanowienia. Po każdym przykładzie zmień jedną wartość, uruchom go jeszcze raz i sprawdź, dlaczego wynik się zmienił.

## Czego nauczysz się na tej lekcji?

Po ukończeniu lekcji będziesz umieć:

- dodawać, odejmować, mnożyć i dzielić liczby w Pythonie;
- obliczać resztę z dzielenia i sprawdzać, czy liczba jest parzysta;
- porównywać liczby i rozumieć wyniki `True` i `False`;
- korzystać z `if`, `elif` i `else`;
- łączyć warunki za pomocą `and`, `or` i `not`;
- stworzyć prosty program, który sam podejmuje decyzje.

---

## 1. Krótkie przypomnienie z lekcji 1

Przypomnijmy sobie trzy polecenia:

```python
imie = input("Jak masz na imię? ")
wiek = int(input("Ile masz lat? "))
print(f"Cześć, {imie}! Masz {wiek} lat.")
```

Co dzieje się po kolei?

1. `input()` wyświetla pytanie i czeka, aż wpiszesz odpowiedź.
2. Odpowiedź na pierwsze pytanie trafia do zmiennej `imie`.
3. `int()` zamienia tekst wpisany w drugim pytaniu na liczbę całkowitą.
4. `print()` wyświetla zdanie z wartościami zmiennych.

**Przykładowy wynik:**

```text
Jak masz na imię? Ola
Ile masz lat? 16
Cześć, Ola! Masz 16 lat.
```

**Ważne:** `input()` zwraca tekst. Bez `int()` nie możesz bezpośrednio dodawać wpisanego wieku do liczby `1`.

---

## 2. Działania matematyczne

Python potrafi działać jak kalkulator. Zobacz:

```python
print(10 + 3)  # dodawanie: 13
print(10 - 3)  # odejmowanie: 7
print(10 * 3)  # mnożenie: 30
print(10 / 2)  # dzielenie: 5.0
```

W Pythonie `*` oznacza mnożenie, a `/` dzielenie.

### Przydatne operatory

| Znak | Co robi? | Przykład | Wynik |
|---|---|---|---|
| `+` | Dodaje | `7 + 2` | `9` |
| `-` | Odejmuje | `7 - 2` | `5` |
| `*` | Mnoży | `7 * 2` | `14` |
| `/` | Dzieli | `7 / 2` | `3.5` |
| `//` | Dzieli bez części ułamkowej (zaokrągla w dół) | `7 // 2` | `3` |
| `%` | Oblicza resztę z dzielenia | `7 % 2` | `1` |
| `**` | Podnosi do potęgi | `7 ** 2` | `49` |

### Dlaczego `7 / 2` i `7 // 2` dają inne wyniki?

Przy zwykłym dzieleniu:

```python
print(7 / 2)
```

Wynik:

```text
3.5
```

Natomiast:

```python
print(7 // 2)
```

Wynik:

```text
3
```

Operator `//` oblicza dzielenie całkowite z **zaokrągleniem w dół**, a nie po prostu usuwa cyfry po przecinku. Dla liczb ujemnych różnica jest istotna: `-7 // 2` daje `-4`.

### Reszta z dzielenia — znak `%`

Wyobraź sobie 11 cukierków, które chcesz rozdzielić po równo między 3 osoby. Każda dostanie 3 cukierki, a 2 zostaną.

```python
cukierki = 11
osoby = 3

print(cukierki // osoby)  # 3 cukierki dla każdej osoby
print(cukierki % osoby)   # 2 cukierki zostają
```

Właśnie do obliczania tej reszty służy `%`.

### Kolejność działań

Python przestrzega kolejności działań matematycznych.

```python
print(2 + 3 * 4)    # 14
print((2 + 3) * 4)  # 20
```

Najpierw wykonywane jest mnożenie, chyba że użyjesz nawiasów.

**Minićwiczenie 1:** bez uruchamiania programu spróbuj przewidzieć wyniki, a potem sprawdź:

```python
print(15 - 4 * 2)
print(15 % 4)
print(3 ** 3)
```

---

## 3. Liczenie za pomocą zmiennych

Nie musimy wpisywać liczb bezpośrednio do `print()`. Możemy najpierw zapisać je w zmiennych.

```python
cena_zeszytu = 6
liczba_zeszytow = 4

koszt = cena_zeszytu * liczba_zeszytow

print(f"Za zeszyty zapłacisz {koszt} zł.")
```

**Wynik:**

```text
Za zeszyty zapłacisz 24 zł.
```

Prześledź każdą linię:

1. `cena_zeszytu` ma wartość `6`.
2. `liczba_zeszytow` ma wartość `4`.
3. Python wykonuje mnożenie `6 * 4` i zapisuje `24` w zmiennej `koszt`.
4. Na ekranie pojawia się gotowe zdanie.

Możemy też zwiększyć wartość zmiennej:

```python
punkty = 5
punkty = punkty + 2

print(punkty)  # 7
```

Druga linia oznacza: „weź aktualne 5 punktów, dodaj 2 i zapamiętaj nowy wynik”. Krótszy zapis to `punkty += 2`.

**Minićwiczenie 2:** oblicz koszt 3 biletów po 12 zł. Zastosuj trzy zmienne: `cena`, `liczba` i `razem`.

---

## 4. Porównywanie wartości

Program może sprawdzać, czy dana liczba jest większa, mniejsza lub równa innej.

```python
print(8 > 5)
print(8 < 5)
print(8 == 8)
print(8 != 8)
```

**Wynik:**

```text
True
False
True
False
```

- `True` oznacza **prawda** — warunek został spełniony.
- `False` oznacza **fałsz** — warunek nie został spełniony.

Te wartości nazywamy **wartościami logicznymi**.

| Znak | Znaczenie | Przykład |
|---|---|---|
| `>` | większe niż | `10 > 5` |
| `<` | mniejsze niż | `3 < 8` |
| `>=` | większe lub równe | `18 >= 18` |
| `<=` | mniejsze lub równe | `5 <= 6` |
| `==` | równe | `4 == 4` |
| `!=` | różne | `4 != 7` |

**Nie pomyl tych znaków:**

- `liczba = 10` — zapisuje `10` w zmiennej;
- `liczba == 10` — sprawdza, czy w zmiennej znajduje się `10`.

### Przykład: czy wystarczy pieniędzy?

```python
pieniadze = 20
cena = 15

print(pieniadze >= cena)
```

Program wyświetli `True`, bo 20 zł wystarcza na zakup za 15 zł.

---

## 5. Instrukcja `if`, `elif`, `else`

W lekcji 1 poznałeś już `if` („jeżeli”) i `else` („w przeciwnym razie”). Teraz dodamy `elif`, czyli „w przeciwnym razie, jeżeli...”.

Wyobraź sobie, że nauczyciel sprawdza liczbę punktów z kartkówki:

- od 90 punktów: „Świetny wynik”;
- od 50 do 89 punktów: „Zaliczone”;
- mniej niż 50 punktów: „Do poprawy”.

```python
punkty = int(input("Ile punktów zdobyłeś? "))

if punkty >= 90:
    print("Świetny wynik!")
elif punkty >= 50:
    print("Zaliczone.")
else:
    print("Do poprawy.")
```

Jak program podejmuje decyzję?

1. Najpierw sprawdza `punkty >= 90`.
2. Jeśli to prawda, wyświetla `Świetny wynik!` i pomija pozostałe gałęzie.
3. Jeśli to fałsz, sprawdza `punkty >= 50`.
4. Jeśli drugi warunek jest prawdziwy, wyświetla `Zaliczone.`.
5. Jeśli oba są fałszywe, wykonuje polecenie pod `else`.

**Przykłady działania:**

| Wpisane punkty | Komunikat |
|---|---|
| `95` | Świetny wynik! |
| `90` | Świetny wynik! |
| `75` | Zaliczone. |
| `50` | Zaliczone. |
| `49` | Do poprawy. |

### Dlaczego kolejność jest ważna?

Wyobraź sobie, że najpierw sprawdzilibyśmy `punkty >= 50`, a dopiero potem `punkty >= 90`. Osoba z 95 punktami dostałaby komunikat `Zaliczone.`, ponieważ pierwszy warunek byłby już prawdziwy. Dlatego **zaczynamy od bardziej szczegółowego lub wyższego progu**.

### Wcięcia i dwukropki

```python
if punkty >= 50:
    print("Udało się!")
```

- `:` po warunku rozpoczyna blok instrukcji;
- cztery spacje przed `print()` mówią, że to polecenie należy do `if`.

Brak dwukropka albo odpowiedniego wcięcia zwykle powoduje błąd programu.

**Minićwiczenie 3:** zmień progi na: co najmniej 80 punktów — „Bardzo dobrze”, co najmniej 40 — „Wystarczająco”, poniżej 40 — „Spróbuj ponownie”.

---

## 6. Łączenie warunków: `and`, `or`, `not`

Czasami jeden warunek nie wystarczy. Na przykład na pewną atrakcję można wejść tylko wtedy, gdy ma się **co najmniej 12 lat i co najmniej 140 cm wzrostu**.

```python
wiek = 14
wzrost = 150

if wiek >= 12 and wzrost >= 140:
    print("Możesz wejść na atrakcję.")
else:
    print("Nie spełniasz warunków wejścia.")
```

### `and` — oba warunki muszą być prawdziwe

| Wiek min. 12 lat | Wzrost min. 140 cm | Można wejść? |
|---|---|---|
| Tak | Tak | Tak |
| Tak | Nie | Nie |
| Nie | Tak | Nie |
| Nie | Nie | Nie |

### `or` — wystarczy jeden warunek

Załóżmy, że zniżka przysługuje osobom poniżej 18 lat **lub** osobom, które ukończyły 65 lat:

```python
wiek = int(input("Podaj swój wiek: "))

if wiek < 18 or wiek >= 65:
    print("Przysługuje Ci zniżka.")
else:
    print("Obowiązuje cena normalna.")
```

`or` oznacza, że co najmniej jeden z dwóch warunków musi być prawdziwy.

### `not` — odwrócenie warunku

```python
pada_deszcz = False

if not pada_deszcz:
    print("Możemy wyjść na spacer.")
```

`not False` daje `True`, dlatego program wyświetla komunikat. `not` można rozumieć jako „nie”.

**Ważne:** w rzeczywistym programie sprawdzalibyśmy także inne warunki wyjścia na spacer. Tutaj ćwiczymy tylko zasadę działania `not`.

---

## 7. Sprawdzanie, czy liczba jest parzysta

To bardzo popularne zadanie na początku nauki programowania.

Liczba parzysta dzieli się przez 2 bez reszty. Wykorzystamy więc operator `%`.

```python
liczba = int(input("Podaj liczbę całkowitą: "))

if liczba % 2 == 0:
    print("To liczba parzysta.")
else:
    print("To liczba nieparzysta.")
```

Spójrz na środkowy fragment:

```python
liczba % 2 == 0
```

Oznacza on: „czy reszta z dzielenia liczby przez 2 wynosi zero?”.

- `10 % 2` daje `0`, więc 10 jest parzyste;
- `11 % 2` daje `1`, więc 11 jest nieparzyste;
- `0 % 2` daje `0`, więc **zero także jest liczbą parzystą**.

**Minićwiczenie 4:** sprawdź działanie programu dla `0`, `1`, `8` i `-3`.

---

## 8. Projekt lekcji: kasa biletowa

Napiszemy program, który oblicza cenę biletu w zależności od wieku klienta.

Załóżmy, że obowiązuje **wymyślony na potrzeby ćwiczenia cennik**:

| Wiek | Cena biletu |
|---|---|
| 0–6 lat | 0 zł |
| 7–17 lat | 12 zł |
| 18–64 lata | 20 zł |
| 65 lat i więcej | 10 zł |

### Krok 1: pobierz wiek

```python
wiek = int(input("Podaj wiek klienta: "))
```

### Krok 2: wybierz odpowiednią cenę

```python
if wiek < 0:
    print("Błąd: wiek nie może być ujemny.")
elif wiek <= 6:
    print("Bilet jest bezpłatny.")
elif wiek <= 17:
    print("Cena biletu: 12 zł.")
elif wiek <= 64:
    print("Cena biletu: 20 zł.")
else:
    print("Cena biletu: 10 zł.")
```

Dlaczego wystarczy napisać `wiek <= 17`, a nie `wiek >= 7 and wiek <= 17`? Bo jeśli program doszedł do tej linijki, to wie już, że wiek jest większy niż 6. Wcześniejszy warunek nie został spełniony.

### Kompletny kod projektu

Zapisz poniższy kod w pliku **`lekcja_2_bilety.py`**:

```python
# Prosty program do obliczania ceny biletu.
# Cennik jest przykładowy i służy wyłącznie do nauki.

wiek = int(input("Podaj wiek klienta: "))

if wiek < 0:
    print("Błąd: wiek nie może być ujemny.")
elif wiek <= 6:
    print("Bilet jest bezpłatny.")
elif wiek <= 17:
    print("Cena biletu: 12 zł.")
elif wiek <= 64:
    print("Cena biletu: 20 zł.")
else:
    print("Cena biletu: 10 zł.")
```

Możesz uruchomić program przyciskiem **Run** w Thonny lub w terminalu poleceniem `python3 lekcja_2_bilety.py` (na niektórych komputerach zamiast `python3` używa się `python` lub `py`).

### Testowanie programu

Uruchom program kilkukrotnie, podając kolejno: `-1`, `0`, `6`, `7`, `17`, `18`, `64`, `65`, `80`. Sprawdź, czy za każdym razem wyświetla właściwą cenę.

> **Uwaga:** jeśli wpiszesz zamiast liczby np. `abc`, funkcja `int()` zgłosi błąd. Nie musisz jeszcze wiedzieć, jak go obsłużyć — nauczymy się tego w późniejszej lekcji.

---

## 9. Typowe błędy początkujących

### Błąd 1: użycie `=` zamiast `==`

Niepoprawnie:

```python
# if liczba = 5:
#     print("To pięć")
```

Poprawnie:

```python
liczba = 5

if liczba == 5:
    print("To pięć")
```

### Błąd 2: brak `:`

Niepoprawnie:

```python
# if wiek >= 18
#     print("Pełnoletni")
```

Poprawnie:

```python
wiek = 18

if wiek >= 18:
    print("Pełnoletni")
```

### Błąd 3: brak wcięcia

Niepoprawnie:

```python
# if 10 > 5:
# print("10 jest większe")
```

Poprawnie:

```python
if 10 > 5:
    print("10 jest większe")
```

### Błąd 4: zapomniane `int()`

Niepoprawnie:

```python
# wiek = input("Podaj wiek: ")
# print(wiek + 1)
```

Poprawnie:

```python
wiek = int(input("Podaj wiek: "))
print(wiek + 1)
```

### Błąd 5: nieprawidłowe progi

Sprawdź zawsze wartości graniczne. Jeśli zniżka obowiązuje **do 17 lat włącznie**, to warunek `wiek <= 17` jest poprawny, ale `wiek < 17` pomija siedemnastolatków.

---

## 10. Zadania do samodzielnego wykonania

**Ważne:** spróbuj zrobić zadania bez zaglądania do rozwiązań. Nie szkodzi, jeśli na początku zajmie to trochę czasu.

### Zadanie 1 — zakupy (łatwe)

Napisz program, który:

1. Pyta o cenę jednego długopisu (całkowita liczba złotych).
2. Pyta, ile długopisów kupujesz.
3. Oblicza łączny koszt.
4. Wyświetla: `Za 4 długopisy zapłacisz 12 zł.` (dla ceny 3 zł za sztukę).

**Podpowiedź:** użyj `*` oraz f-stringa.

### Zadanie 2 — parzysta czy nieparzysta? (łatwe)

Zapytaj o liczbę całkowitą i wyświetl, czy jest parzysta, czy nieparzysta.

**Podpowiedź:** użyj `% 2`.

### Zadanie 3 — dodatnia, ujemna czy zero? (średnie)

Zapytaj o liczbę i wyświetl jeden z trzech komunikatów:

- `Liczba dodatnia.`
- `Liczba ujemna.`
- `To zero.`

**Podpowiedź:** użyj `if`, `elif` i `else`.

### Zadanie 4 — wynik sprawdzianu (średnie)

Uczeń wpisuje liczbę punktów od 0 do 100. Program ma podać wynik według tabeli:

| Punkty | Komunikat |
|---|---|
| 0–49 | `Niezaliczone` |
| 50–74 | `Zaliczone` |
| 75–89 | `Dobry wynik` |
| 90–100 | `Świetny wynik` |

Jeśli wpisze wartość mniejszą niż 0 lub większą niż 100, wyświetl `Niepoprawna liczba punktów`.

**Podpowiedź:** najpierw sprawdź, czy punkty są poza dozwolonym zakresem. Pomogą `or` i `elif`.

### Zadanie 5 — wejście na atrakcję (średnie)

Program pyta o wiek oraz wzrost w centymetrach. Na atrakcję mogą wejść osoby, które mają **co najmniej 12 lat i co najmniej 140 cm wzrostu**. Wyświetl, czy dana osoba spełnia warunki.

Jeśli wiek albo wzrost jest ujemny, wyświetl `Niepoprawne dane`.

**Podpowiedź:** użyj `and` i warunków porównania.

### Zadanie dodatkowe — ulepsz kasa biletową

W projekcie z punktu 8 po wybraniu ceny biletu wyświetl również informację, ile pieniędzy zostanie klientowi, jeśli ma 50 zł. Najłatwiej będzie utworzyć zmienną `cena_biletu` w każdej gałęzi dla prawidłowego wieku, a obliczenie reszty wykonać dopiero po ustaleniu ceny. Zastanów się, jak uniknąć liczenia reszty przy ujemnym wieku.

---

## 11. Rozwiązania zadań

**Zajrzyj tutaj dopiero po samodzielnej próbie.** To są przykładowe rozwiązania — jeden problem można rozwiązać na kilka sposobów.

### Rozwiązanie zadania 1

```python
cena = int(input("Cena jednego długopisu: "))
liczba = int(input("Ile długopisów kupujesz? "))

razem = cena * liczba

print(f"Za {liczba} długopisy zapłacisz {razem} zł.")
```

`int()` zamienia wpisane odpowiedzi na liczby. `*` oblicza koszt wszystkich długopisów.

### Rozwiązanie zadania 2

```python
liczba = int(input("Podaj liczbę: "))

if liczba % 2 == 0:
    print("Liczba parzysta.")
else:
    print("Liczba nieparzysta.")
```

Jeśli reszta z dzielenia przez 2 wynosi 0, liczba jest parzysta.

### Rozwiązanie zadania 3

```python
liczba = int(input("Podaj liczbę: "))

if liczba > 0:
    print("Liczba dodatnia.")
elif liczba < 0:
    print("Liczba ujemna.")
else:
    print("To zero.")
```

Gdy liczba nie jest ani większa, ani mniejsza od zera, musi być równa zero.

### Rozwiązanie zadania 4

```python
punkty = int(input("Podaj punkty (0-100): "))

if punkty < 0 or punkty > 100:
    print("Niepoprawna liczba punktów")
elif punkty >= 90:
    print("Świetny wynik")
elif punkty >= 75:
    print("Dobry wynik")
elif punkty >= 50:
    print("Zaliczone")
else:
    print("Niezaliczone")
```

Pierwszy warunek odrzuca liczby poza zakresem. Następne sprawdzamy od najwyższego progu do najniższego.

### Rozwiązanie zadania 5

```python
wiek = int(input("Podaj wiek: "))
wzrost = int(input("Podaj wzrost w cm: "))

if wiek < 0 or wzrost < 0:
    print("Niepoprawne dane")
elif wiek >= 12 and wzrost >= 140:
    print("Możesz wejść na atrakcję.")
else:
    print("Nie spełniasz warunków wejścia.")
```

`or` wykrywa błąd w którejkolwiek z dwóch wartości. `and` wymaga spełnienia obu warunków wejścia.

### Przykładowe rozwiązanie zadania dodatkowego

```python
wiek = int(input("Podaj wiek klienta: "))

if wiek < 0:
    print("Niepoprawny wiek")
else:
    if wiek <= 6:
        cena_biletu = 0
    elif wiek <= 17:
        cena_biletu = 12
    elif wiek <= 64:
        cena_biletu = 20
    else:
        cena_biletu = 10

    reszta = 50 - cena_biletu
    print(f"Cena biletu: {cena_biletu} zł.")
    print(f"Z 50 zł pozostanie: {reszta} zł.")
```

To przykład **zagnieżdżonego warunku**: wewnątrz `else` jest drugi zestaw warunków. Wcięcia pokazują, które polecenia do niego należą. Dzięki temu dla ujemnego wieku nie obliczamy ceny ani reszty.

---

## 12. Sprawdź, co zapamiętałeś

Spróbuj odpowiedzieć bez uruchamiania kodu.

1. Jaki wynik daje `17 % 5`?
2. Czym różnią się `=` i `==`?
3. Czy `10 >= 10` jest prawdą?
4. Co oznacza `and`?
5. Kiedy wykonuje się kod pod `else`?
6. Jaki wynik daje `2 + 3 * 2`?
7. Jak sprawdzić, czy liczba jest parzysta?
8. Czy po spełnieniu pierwszego `if` program sprawdza następne `elif` z tego samego łańcucha?

<details>
<summary>Odpowiedzi — otwórz po rozwiązaniu</summary>

1. `2`.
2. `=` przypisuje wartość, `==` porównuje wartości.
3. Tak, daje `True`.
4. Oba warunki muszą być prawdziwe.
5. Gdy żaden wcześniejszy warunek w łańcuchu `if`/`elif` nie został spełniony.
6. `8`.
7. Sprawdzić `liczba % 2 == 0`.
8. Nie. Wykonywana jest tylko pierwsza pasująca gałąź.

</details>

---

## 13. Podsumowanie

W tej lekcji poznałeś:

- operatory `+`, `-`, `*`, `/`, `//`, `%`, `**`;
- porównania `>`, `<`, `>=`, `<=`, `==`, `!=`;
- wartości logiczne `True` i `False`;
- instrukcje `if`, `elif`, `else`;
- łączenie warunków przez `and`, `or`, `not`;
- sprawdzanie liczby parzystej oraz wybieranie ceny biletu.

**Zadanie na koniec:** bez zaglądania do rozwiązania napisz ponownie program „kasa biletowa” i sprawdź go dla wieku `6`, `7`, `17`, `18`, `64` i `65`.

**Następna lekcja (3):** pętle `for` i `while`, czyli jak sprawić, żeby komputer powtarzał czynności bez przepisywania tych samych poleceń wiele razy.
