# Python od zera — Lekcja 6A. Korepetycje z biblioteki `math`

**Poziom:** nauka od podstaw  
**Temat:** `math`, pierwiastki, zaokrąglanie, stopnie, radiany, sinus i cosinus — co, jak i dlaczego  
**Czas:** około 90–120 minut (możesz podzielić materiał na dwa spotkania)  
**Potrzebujesz:** Pythona 3 oraz edytora, np. Thonny lub Visual Studio Code.

> **Czym jest ten materiał?** To **rozwinięcie lekcji 6**, a nie nowa lekcja wymagająca dodatkowych umiejętności. Wyjaśniamy te same zagadnienia wolniej, z małymi przykładami i odpowiedzią na pytanie **„dlaczego to działa?”**. Nie musisz znać żadnego innego języka programowania ani zaawansowanej matematyki.

> **Jak się uczyć?** Przy każdym przykładzie: **(1)** przeczytaj, **(2)** spróbuj przewidzieć wynik, **(3)** uruchom kod, **(4)** zmień jedną liczbę, **(5)** sprawdź, czy umiesz wytłumaczyć wynik własnymi słowami. Nie przepisuj wszystkiego naraz. Jeśli coś jest niejasne, wróć do ostatniego przykładu, który rozumiesz.

---

## Czego nauczysz się na korepetycjach?

Po zakończeniu powinieneś umieć samodzielnie odpowiedzieć na pytania:

- Po co w ogóle piszemy `import math`?
- Dlaczego `math.pi` **nie** ma nawiasów, a `math.sqrt(25)` **ma**?
- Co oznaczają `**`, `math.sqrt()`, `round()`, `math.floor()` i `math.ceil()`?
- Dlaczego `math.sin(30)` nie oblicza sinusa z **30 stopni**?
- Skąd biorą się radiany i dlaczego Python ich używa?
- Co naprawdę obliczają sinus i cosinus?
- Jak od pojedynczego kąta dojść do tabeli od **1° do 89°**?
- Dlaczego czasem pojawia się `6.123e-17` zamiast zera?
- Jak rozpoznać, czy błąd pochodzi z matematyki, z kodu czy tylko z formatu wyniku?

## 1. Przypomnienie: program to instrukcje wykonywane po kolei

Zacznij od trzech prostych linii:

```python
liczba = 4
wynik = liczba * liczba
print(wynik)
```

**Co robi komputer?**

1. Zapisuje wartość `4` pod nazwą `liczba`.
2. Oblicza `4 * 4`, czyli `16`, i zapisuje wynik w zmiennej `wynik`.
3. Wypisuje `16` na ekranie.

**Wynik:**

```text
16
```

Zmienna jest jak podpisana przegródka na wartość. Funkcja natomiast jest jak małe narzędzie: dostaje dane, wykonuje zadanie i może zwrócić wynik.

```python
def kwadrat(liczba):
    return liczba * liczba

print(kwadrat(4))
```

Zapis `kwadrat(4)` oznacza: **uruchom funkcję `kwadrat` z liczbą 4**. Słowo `return` oddaje obliczoną liczbę do miejsca, gdzie funkcja została wywołana. Dopiero `print()` ją wyświetla.

**Zapamiętaj:** `return` **zwraca**, a `print()` **pokazuje**.

## 2. Dlaczego istnieje biblioteka `math`?

Python ma od razu wiele podstawowych możliwości, np. `print()` i `input()`. Nie wszystkie narzędzia muszą być jednak dostępne pod krótką nazwą. Część jest pogrupowana w **modułach**.

Wyobraź sobie szufladę podpisaną „matematyka”. Znajdziesz w niej narzędzia takie jak pierwiastek, sinus i cosinus. Moduł `math` jest taką szufladą dla programisty.

```python
import math

print(math.sqrt(25))
```

**Wynik:**

```text
5.0
```

Rozłóżmy zapis na części:

| Fragment | Znaczenie |
|---|---|
| `import` | Polecenie, aby udostępnić moduł w programie. |
| `math` | Nazwa modułu z narzędziami matematycznymi. |
| `.` | Oddziela nazwę modułu od jego elementu. |
| `sqrt` | Nazwa funkcji obliczającej pierwiastek kwadratowy. |
| `(25)` | Wartość przekazana do funkcji. |
| `print(...)` | Wyświetla otrzymany wynik. |

**Dlaczego `math.sqrt`, a nie samo `sqrt`?** Ponieważ w ten sposób wskazujesz dokładnie, z którego modułu pochodzi funkcja.

**Dlaczego wynik to `5.0`, a nie `5`?** `math.sqrt()` zwraca liczbę zmiennoprzecinkową (`float`). `5.0` ma tę samą wartość liczbową co `5`, ale inną postać i typ.

### Pierwszy mały eksperyment

```python
import math

print(math.sqrt(9))
print(math.sqrt(16))
print(math.sqrt(2))
```

Zanim uruchomisz, zastanów się: które dwa wyniki będą liczbami całkowitymi matematycznie, a który będzie wymagał przybliżenia?

**Wynik:**

```text
3.0
4.0
1.4142135623730951
```

Ostatnia liczba jest przybliżeniem pierwiastka z `2`.

### Stała a funkcja: skąd różnica w nawiasach?

```python
import math

print(math.pi)
print(math.sqrt(16))
```

`math.pi` jest **gotową wartością** liczby π (pi) — nie trzeba jej obliczać, więc **nie piszemy `()`**. `math.sqrt()` jest **funkcją**, której podajemy liczbę do obliczenia — dlatego ma nawiasy.

- `math.pi` → wartość (liczba).
- `math.sqrt(16)` → wywołanie funkcji z argumentem.
- `math.pi()` → błąd: próbujesz „wywołać” liczbę jak funkcję.

### Sprawdź zrozumienie A

Bez uruchamiania odpowiedz: czy `math.sqrt(36)` jest wartością czy wywołaniem funkcji? A `math.pi`? Dlaczego po `import math` piszemy kropkę?

---

## 3. Potęgowanie i pierwiastki — żadnej magii

Potęgowanie oznacza wielokrotne mnożenie tej samej liczby.

**Przykład:** `2³ = 2 × 2 × 2 = 8`.

W Pythonie potęgowanie zapisujemy jako `**`:

```python
print(2 ** 3)
print(5 ** 2)
```

**Wynik:**

```text
8
25
```

Uwaga: znak `^` **nie oznacza potęgowania** w Pythonie. Nie zastępuj nim `**`.

**Pierwiastek kwadratowy** to działanie odwrotne do podnoszenia do kwadratu. Szukamy liczby, która pomnożona przez samą siebie daje podaną wartość.

- `√9 = 3`, bo `3 × 3 = 9`.
- `√49 = 7`, bo `7 × 7 = 49`.

```python
import math

liczba = 49
pierwiastek = math.sqrt(liczba)

print(pierwiastek)
```

**Wynik:** `7.0`.

W zwykłych liczbach rzeczywistych nie obliczamy pierwiastka kwadratowego z liczby ujemnej. Dlatego `math.sqrt(-9)` zgłosi błąd `ValueError`. To nie jest przypadkowa awaria: przekazaliśmy funkcji wartość spoza jej dozwolonego zakresu.

### Sprawdź zrozumienie B

Co zwróci `math.sqrt(64)`? Co policzy `3 ** 2`? Czy `math.sqrt(9)` i `9 ** 2` robią to samo?

---

## 4. Po co liczba π (pi)? Obliczmy prawdziwy przykład

Liczba π jest w przybliżeniu równa `3.14159`. Pojawia się w obliczeniach dotyczących kół i okręgów.

Dwa wzory szkolne:

- **pole koła:** `π × r²`;
- **obwód okręgu:** `2 × π × r`.

Litera `r` oznacza **promień** — odległość od środka koła do jego brzegu.

Weźmy promień `r = 3`.

**Najpierw policz ręcznie:**

1. `r² = 3 × 3 = 9`.
2. Pole `= π × 9 ≈ 28.2743`.
3. Obwód `= 2 × π × 3 ≈ 18.8496`.

Teraz ten sam plan w Pythonie:

```python
import math

promien = 3
pole = math.pi * promien ** 2
obwod = 2 * math.pi * promien

print(f"Pole: {pole:.2f}")
print(f"Obwód: {obwod:.2f}")
```

**Wynik:**

```text
Pole: 28.27
Obwód: 18.85
```

Ważne: w programie `promien ** 2` oznacza promień podniesiony do kwadratu, a nie „pomnóż przez dwa”. Z kolei `2 * math.pi` to **mnożenie**.

### Dlaczego nie wpisujemy `3.14` zamiast `math.pi`?

Bo `3.14` jest mocniej zaokrąglone i daje mniej dokładny wynik. `math.pi` to wygodna, dokładniejsza wartość przechowywana przez Pythona.

---

## 5. Co to znaczy „zaokrąglić wynik”?

Komputer często oblicza więcej cyfr, niż chcemy wyświetlić. Na przykład pole koła dla promienia 3 to w przybliżeniu `28.274333...`. W szkolnym zadaniu możemy potrzebować wyniku `28.27`.

Poznaj trzy różne pomysły, które często są mylone.

### `round()` — zaokrąglanie liczby

```python
liczba = 12.3456
print(round(liczba, 2))
```

**Wynik:** `12.35`.

Wskazówka: `round(liczba, 2)` tworzy nowy wynik liczbowy zaokrąglony do dwóch miejsc po kropce. Nie gwarantuje, że przy wyświetlaniu zawsze zobaczysz dokładnie dwie cyfry po kropce.

### `:.2f` — sposób wyświetlania liczby

```python
liczba = 3.5
print(f"{liczba:.2f}")
```

**Wynik:**

```text
3.50
```

W zapisie `:.2f`:

- `:` rozpoczyna instrukcję formatowania;
- `.2` oznacza dwie cyfry po kropce;
- `f` oznacza wyświetlanie w formacie liczby zmiennoprzecinkowej.

**To nie zmienia wartości w zmiennej `liczba`.** Zmienia tylko zapis wyświetlany na ekranie.

```python
liczba = 3.5
print(f"{liczba:.2f}")
print(liczba)
```

**Wynik:**

```text
3.50
3.5
```

### `floor()` i `ceil()` — zawsze w określonym kierunku

`math.floor()` wybiera **największą liczbę całkowitą, która nie przekracza podanej wartości**. `math.ceil()` wybiera **najmniejszą liczbę całkowitą, która nie jest od niej mniejsza**.

```python
import math

print(math.floor(4.8))
print(math.ceil(4.2))
print(math.floor(-2.3))
print(math.ceil(-2.3))
```

**Wynik:**

```text
4
5
-3
-2
```

Przy liczbach ujemnych łatwo się pomylić: na osi liczbowej `-3` leży **niżej** niż `-2.3`, dlatego `floor(-2.3)` wynosi `-3`.

### Uważaj na wartości typu `float`

Liczby z częścią ułamkową mogą być przechowywane w przybliżeniu. Dlatego:

```python
print(0.1 + 0.2)
```

może wyświetlić:

```text
0.30000000000000004
```

To normalna cecha obliczeń zmiennoprzecinkowych, nie błąd Twojego programu. `round()` w Pythonie nie zawsze zachowuje się tak jak szkolna reguła „5 zawsze w górę” — np. `round(2.5)` daje `2`, a `round(3.5)` daje `4`. Dla naszych ćwiczeń wyniki przybliżone będziemy zwykle **formatować** przez `:.2f` lub `:.4f`.

### Sprawdź zrozumienie C

Co zobaczysz dla `print(f"{7:.3f}")`? Czy `math.floor(-1.2)` daje `-1` czy `-2`? Co zmieni `:.4f` w programie: obliczenia czy tylko wygląd wyniku?

---

## 6. Sinus i cosinus zaczynają się od trójkąta

Zanim przejdziemy do Pythona, przypomnijmy jedną rzecz z matematyki.

W **trójkącie prostokątnym** jest jeden kąt prosty, czyli 90°. Najdłuższy bok, leżący naprzeciw tego kąta, nazywamy **przeciwprostokątną**.

Wybieramy jeden z dwóch pozostałych (ostrych) kątów, np. kąt `α`. Patrząc na **ten konkretny kąt**, dwa krótsze boki nazywamy:

- **przeciwległy** — leży naprzeciw wybranego kąta;
- **przyległy** — dotyka tego kąta i nie jest przeciwprostokątną.

Dwa szkolne wzory:

**sinus kąta = bok przeciwległy / przeciwprostokątna**  
**cosinus kąta = bok przyległy / przeciwprostokątna**

### Przykład z bokami 3, 4, 5

Trójkąt ma boki o długościach `3`, `4` i `5`; przeciwprostokątna ma długość `5`. Wybieramy taki kąt ostry, dla którego bok `3` jest przeciwległy, a `4` przyległy.

1. Sinus `= 3 / 5 = 0.6`.
2. Cosinus `= 4 / 5 = 0.8`.

```python
bok_przeciwlegly = 3
bok_przylegly = 4
przeciwprostokatna = 5

sinus = bok_przeciwlegly / przeciwprostokatna
cosinus = bok_przylegly / przeciwprostokatna

print(sinus)
print(cosinus)
```

**Wynik:**

```text
0.6
0.8
```

Nie potrzebowaliśmy jeszcze `math.sin()`, bo **znamy długości boków**. A jeśli znamy **kąt**, np. 30°, ale nie mamy długości boków? Wtedy wygodnie jest użyć `math.sin()` i `math.cos()`.

**Ważna obserwacja:** dla kątów ostrych w trójkącie prostokątnym sinus i cosinus są stosunkami długości boków. Dlatego otrzymujemy liczby od `0` do `1`. Ogólnie funkcje sinus i cosinus są zdefiniowane również dla innych kątów i mogą dawać wartości ujemne, ale w tej lekcji najczęściej pracujemy z `0°–90°`.

### Sprawdź zrozumienie D

Jeśli dla wybranego kąta bok przeciwległy ma długość `6`, przyległy `8`, a przeciwprostokątna `10`, to ile wynoszą sinus i cosinus tego kąta? Spróbuj odpowiedzieć bez Pythona.

---

## 7. Stopnie i radiany — skąd dwa sposoby mierzenia kąta?

Długość odcinka możemy podać w centymetrach lub metrach. Kąt też można opisać w **różnych jednostkach**.

### Stopnie

Znasz je ze szkoły:

- pełny obrót: `360°`;
- pół obrotu: `180°`;
- ćwierć obrotu: `90°`.

### Radiany

W matematyce istnieje także jednostka **radian**. Jej definicja jest związana z długością łuku okręgu. Na razie najważniejsze jest zrozumienie, że **opisuje ten sam kąt w innej jednostce**.

Zapamiętaj jedną parę:

**180° = π radianów.**

Z niej wynikają inne:

| Stopnie | Radiany | Przybliżenie |
|---:|---:|---:|
| 0° | 0 | 0.0000 |
| 30° | π / 6 | 0.5236 |
| 45° | π / 4 | 0.7854 |
| 60° | π / 3 | 1.0472 |
| 90° | π / 2 | 1.5708 |
| 180° | π | 3.1416 |
| 360° | 2π | 6.2832 |

### Przeliczanie krok po kroku: 30°

Skoro `180°` odpowiada `π`, to `30°` stanowi `30 / 180 = 1 / 6` półobrotu.

Zatem:

`30° = 30 × π / 180 = π / 6 ≈ 0.5236 rad`.

W Pythonie moglibyśmy zapisać wzór ręcznie:

```python
import math

kat_stopnie = 30
kat_radiany = kat_stopnie * math.pi / 180
print(f"{kat_radiany:.4f}")
```

**Wynik:** `0.5236`.

Ale Python ma gotową funkcję, więc czytelniej jest napisać:

```python
import math

kat_stopnie = 30
kat_radiany = math.radians(kat_stopnie)
print(f"{kat_radiany:.4f}")
```

**Wynik:** ponownie `0.5236`.

### A w drugą stronę?

`math.degrees()` zamienia radiany na stopnie.

```python
import math

print(math.degrees(math.pi))
print(math.degrees(math.pi / 2))
```

**Wynik:**

```text
180.0
90.0
```

**Najważniejsze zdanie w tej lekcji:** `math.sin()` i `math.cos()` w Pythonie oczekują kąta podanego **w radianach**, nie w stopniach.

### Dlaczego to takie ważne?

Jeśli wpiszesz:

```python
import math

print(math.sin(30))
```

Python policzy sinus **30 radianów**, a nie sinus **30°**. Program zadziała, ale otrzymasz **inny wynik niż oczekiwany w zadaniu szkolnym**.

Poprawnie:

```python
import math

print(math.sin(math.radians(30)))
```

**Wynik:** około `0.5`.

**Sposób zapamiętania:** *stopnie → `math.radians()` → `math.sin()` albo `math.cos()`*.

---

## 8. Sinus i cosinus w Pythonie, bez skrótów myślowych

Teraz połączmy dotychczasowe informacje.

```python
import math

kat_stopnie = 30
kat_radiany = math.radians(kat_stopnie)

sinus = math.sin(kat_radiany)
cosinus = math.cos(kat_radiany)

print(f"sin(30°) = {sinus:.4f}")
print(f"cos(30°) = {cosinus:.4f}")
```

**Wynik:**

```text
sin(30°) = 0.5000
cos(30°) = 0.8660
```

### Prześledź program jak detektyw

| Krok | Instrukcja | Co mamy po jej wykonaniu? |
|---|---|---|
| 1 | `import math` | Możemy korzystać z narzędzi `math`. |
| 2 | `kat_stopnie = 30` | `kat_stopnie` przechowuje `30`. |
| 3 | `math.radians(kat_stopnie)` | Zamiana `30°` na około `0.5236` rad. |
| 4 | `math.sin(kat_radiany)` | Otrzymujemy około `0.5`. |
| 5 | `math.cos(kat_radiany)` | Otrzymujemy około `0.8660`. |
| 6 | `print(...)` | Pokazujemy wyniki z czterema miejscami po kropce. |

Co byłoby, gdybyśmy pominęli krok 3? W krokach 4 i 5 podstawilibyśmy `30`, czyli **30 radianów**. Dlatego wynik nie byłby sinusem i cosinusem z 30°.

### Miniexperyment: zmień tylko jedną liczbę

Zamień `kat_stopnie = 30` kolejno na `0`, `45`, `60` i `90`. Zapisz wyniki i porównaj z tabelą:

| Kąt | Sinus (około) | Cosinus (około) |
|---:|---:|---:|
| 0° | 0.0000 | 1.0000 |
| 30° | 0.5000 | 0.8660 |
| 45° | 0.7071 | 0.7071 |
| 60° | 0.8660 | 0.5000 |
| 90° | 1.0000 | 0.0000 |

Zauważ, że od `0°` do `90°` **sinus rośnie, a cosinus maleje**. Dla `45°` są równe.

### Dlaczego zamiast zera widzę `6.123233995736766e-17`?

Dla `90°` cosinus matematycznie wynosi `0`. Komputer pracuje jednak na przybliżeniach i może zwrócić bardzo małą liczbę:

```text
6.123233995736766e-17
```

Zapis `e-17` oznacza „razy 10 do potęgi minus 17”, czyli liczbę niezwykle bliską zeru. To **nie** oznacza, że wzór jest zły.

```python
import math

wynik = math.cos(math.radians(90))
print(wynik)
print(f"{wynik:.4f}")
```

**Wynik:** pierwsza linia będzie bardzo bliska zeru, a druga pokaże `0.0000`.

### Sprawdź zrozumienie E

Dlaczego `math.sin(math.radians(60))` jest poprawne dla 60°, a `math.sin(60)` nie? Co robi `:.4f`?

---

## 9. Jak z jednego kąta przejść do 89 kątów? Powoli, w pięciu etapach

W lekcji 3 poznaliśmy pętle `for` i `range()`. Nie musimy pisać 89 podobnych instrukcji. Wystarczy powtarzać obliczenia dla kolejnych kątów.

### Etap 1 — tylko wypisywanie liczb

```python
for kat in range(1, 4):
    print(kat)
```

**Wynik:**

```text
1
2
3
```

**Dlaczego nie ma `4`?** Funkcja `range(1, 4)` zaczyna od `1`, ale **nie obejmuje końcowej wartości `4`**. Dlatego `range(1, 90)` daje liczby od **1 do 89**.

### Etap 2 — dołączamy moduł i radiany

```python
import math

for kat in range(1, 4):
    radiany = math.radians(kat)
    print(kat, radiany)
```

Teraz dla każdego kąta zamieniamy stopnie na radiany. Zmienna `radiany` jest liczona od nowa podczas **każdego obrotu pętli**.

### Etap 3 — liczymy sinus

```python
import math

for kat in range(1, 4):
    radiany = math.radians(kat)
    sinus = math.sin(radiany)
    print(kat, sinus)
```

### Etap 4 — dodajemy cosinus i czytelny wydruk

```python
import math

for kat in range(1, 4):
    radiany = math.radians(kat)
    sinus = math.sin(radiany)
    cosinus = math.cos(radiany)

    print(f"{kat}°: sin = {sinus:.4f}, cos = {cosinus:.4f}")
```

**Wynik:**

```text
1°: sin = 0.0175, cos = 0.9998
2°: sin = 0.0349, cos = 0.9994
3°: sin = 0.0523, cos = 0.9986
```

### Etap 5 — zamieniamy 3 kąty na 89

Zmieniamy **tylko jedną rzecz**: `range(1, 4)` na `range(1, 90)`.

```python
import math

print("TABELA SINUSA I COSINUSA")

for kat in range(1, 90):
    radiany = math.radians(kat)
    sinus = math.sin(radiany)
    cosinus = math.cos(radiany)

    print(f"{kat}°: sin = {sinus:.4f}, cos = {cosinus:.4f}")
```

**Dlaczego działa?** Pętla przechodzi przez 89 wartości kąta. Dla każdej z nich wykonuje dokładnie trzy kroki: **zamień stopnie → oblicz dwie wartości → wyświetl**. Nie ma tu żadnego ukrytego mechanizmu.

### Śledzenie pierwszych trzech obrotów pętli

| Obrót | `kat` | `radiany` (około) | `sinus` (około) | `cosinus` (około) |
|---:|---:|---:|---:|---:|
| 1 | 1 | 0.0175 | 0.0175 | 0.9998 |
| 2 | 2 | 0.0349 | 0.0349 | 0.9994 |
| 3 | 3 | 0.0524 | 0.0523 | 0.9986 |

Gdy `kat` osiągnie `89`, pętla wykona ostatni obrót. Następnej wartości `90` nie otrzyma — program kończy pracę.

### Po co wcięcia?

Instrukcje z wcięciem pod `for` są wykonywane dla **każdej** wartości kąta. Jeśli `print(...)` przesuniesz na lewo i usuniesz wcięcie, wykona się **dopiero po zakończeniu pętli** i wyświetli tylko ostatnie obliczone wartości.

---

## 10. Własna funkcja z lekcji 5 — ten sam pomysł w innym opakowaniu

Możesz też schować zamianę stopni na radiany wewnątrz własnej funkcji. Dzięki temu używasz jej później bez przepisywania wzoru.

```python
import math

def sinus_stopnie(kat):
    radiany = math.radians(kat)
    return math.sin(radiany)

print(f"{sinus_stopnie(30):.4f}")
print(f"{sinus_stopnie(90):.4f}")
```

**Wynik:**

```text
0.5000
1.0000
```

Funkcja przyjmuje **stopnie**, sama zamienia je na **radiany**, a następnie **zwraca** sinus. Właśnie dlatego nazwa `sinus_stopnie` jest pomocna — opisuje, czego oczekuje funkcja.

---

## 11. Typowe błędy: jak je rozpoznać i naprawić?

| Problem | Dlaczego się pojawia? | Co poprawić? |
|---|---|---|
| `NameError: name 'math' is not defined` | Nie zaimportowano modułu. | Dodaj `import math` przed użyciem. |
| `TypeError: 'float' object is not callable` | Próbujesz użyć `math.pi()` jak funkcji. | Użyj `math.pi` bez nawiasów. |
| `ValueError: math domain error` | Np. próba `math.sqrt(-4)`. | Sprawdź zakres dopuszczalnych danych. |
| Sinus dla 30° jest ujemny lub inny niż `0.5`. | Podano `30` jako radiany. | Użyj `math.sin(math.radians(30))`. |
| Brakuje kąta 89° albo 90°. | Nieprawidłowa końcówka `range()`. | Pamiętaj: koniec zakresu jest wyłączony. |
| Zamiast `0` pojawia się np. `6.123e-17`. | Wynik przybliżony na liczbach `float`. | Wyświetl np. `:.4f`, nie porównuj bezmyślnie liczb `float` przez `==`. |
| Program liczy tylko jeden kąt. | `print()` jest poza pętlą. | Sprawdź wcięcia pod `for`. |
| Program nie rozumie napisu `30` z `input()`. | `input()` zwraca tekst. | Użyj `float(input(...))` lub `int(input(...))`. |

### Przykład: poprawiamy trzy błędy

Załóżmy, że ktoś chciał wyświetlić liczbę π, policzyć pierwiastek z 9 oraz sinus 30°, ale napisał:

```text
print(math.pi())
print(math.sqrt(-9))
print(math.sin(30))
```

Pierwsza instrukcja błędnie wywołuje liczbę π jak funkcję (i nie ma importu). Druga próbuje liczyć rzeczywisty pierwiastek z liczby ujemnej. Trzecia jest **poprawna składniowo**, ale dotyczy `30` radianów, a nie `30°`.

Poprawna wersja przykładowa:

```python
import math

print(math.pi)
print(math.sqrt(9))
print(math.sin(math.radians(30)))
```

**Pytanie kontrolne:** które z trzech usterek byłyby zgłoszone jako błąd wykonania, a która mogłaby dać **błędny sens matematyczny bez komunikatu o błędzie**?

---

## 12. Samodzielne korepetycje — zadania od najłatwiejszych

**Zasada:** Nie przechodź do kolejnego zadania, dopóki nie potrafisz wyjaśnić, co robi Twój program. Rozwiązania znajdziesz dopiero w rozdziale 14.

### Zadanie 1 — użyj gotowego narzędzia (łatwe)

Zaimportuj moduł `math` i wyświetl pierwiastki z `16`, `25` i `81`, każdy w osobnym wierszu.

**Podpowiedź:** `math.sqrt(...)`.

### Zadanie 2 — rozróżnij funkcję i wartość (łatwe)

Wyświetl liczbę π z trzema miejscami po kropce oraz kwadrat liczby `7`.

**Podpowiedź:** wartość π to `math.pi`; potęgowanie to `**`.

### Zadanie 3 — odgadnij wynik bez komputera (łatwe)

Zapisz na kartce, co wypisze kod:

```python
import math

print(math.floor(-2.4))
print(math.ceil(-2.4))
print(f"{7:.3f}")
```

Dopiero potem go uruchom.

### Zadanie 4 — koło o promieniu 2 (łatwe/średnie)

Oblicz pole koła i obwód okręgu dla promienia `2`. Wyświetl oba wyniki z dwoma miejscami po kropce.

**Podpowiedź:** pole `π × r²`, obwód `2 × π × r`.

### Zadanie 5 — dwa sposoby, ten sam wynik (średnie)

Zamień `45°` na radiany: najpierw własnym wzorem `stopnie * math.pi / 180`, następnie przez `math.radians()`. Wyświetl oba wyniki z czterema miejscami po kropce.

### Zadanie 6 — trygonometria bez `math` (średnie)

Dla trójkąta prostokątnego przyjmij: bok przeciwległy = `6`, przyległy = `8`, przeciwprostokątna = `10`. Oblicz sinus i cosinus wybranego kąta, korzystając tylko z dzielenia.

### Zadanie 7 — dlaczego radiany mają znaczenie? (średnie)

Wypisz obok siebie wyniki `math.sin(60)` i `math.sin(math.radians(60))` z czterema miejscami po kropce. Pod każdym wynikiem w komentarzu wyjaśnij, **który oznacza sinus z 60° i dlaczego**.

### Zadanie 8 — tabela czterech kątów (średnie)

Za pomocą `for` i `range()` wyświetl sinus i cosinus dla **0°, 30°, 60° i 90°**. Każdy wynik pokaż z czterema miejscami po kropce.

**Podpowiedź:** `range(0, 91, 30)`.

### Zadanie 9 — własna funkcja (średnie)

Napisz funkcję `cosinus_stopnie(kat)`, która pobiera kąt w stopniach, zamienia go na radiany i **zwraca** cosinus przez `return`. Sprawdź ją dla `0°` i `60°`.

### Zadanie 10 — popraw program (trudniejsze)

Poniższy kod miał wyświetlać sinus kątów od **1° do 3°**, ale autor popełnił dwa błędy logiczne:

```python
import math

for kat in range(1, 3):
    sinus = math.sin(kat)
    print(f"{kat}: {sinus:.4f}")
```

Popraw program i opisz **dlaczego** każda zmiana była potrzebna.

### Zadanie 11 — mała tabela 10°–80° (trudniejsze)

Napisz program, który wypisze sinus i cosinus dla kątów `10°`, `20°`, `30°`, …, `80°`. Użyj pętli z krokiem `10` i formatowania do czterech miejsc po kropce.

### Zadanie 12 — wyjaśnij, zamiast tylko liczyć (trudniejsze)

Przeczytaj kod:

```python
import math

for kat in range(1, 90):
    radiany = math.radians(kat)
    wynik = math.sin(radiany)
    print(f"{kat}° -> {wynik:.4f}")
```

Napisz własnymi słowami odpowiedzi na cztery pytania:

1. Dlaczego jest `import math`?
2. Dlaczego `range(1, 90)`, a nie `range(1, 89)`?
3. Dlaczego `math.radians(kat)` musi wystąpić przed `math.sin()`?
4. Co się zmieni, jeśli `:.4f` zastąpisz `:.2f`?

---

## 13. Sprawdzian: co wyświetli program?

Spróbuj odpowiedzieć **bez uruchamiania**. Na końcu są odpowiedzi.

**Pytanie A**

```python
import math
print(math.sqrt(36))
```

**Pytanie B**

```python
print(2 ** 4)
```

**Pytanie C**

```python
import math
print(math.degrees(math.pi / 2))
```

**Pytanie D**

```python
for kat in range(1, 5, 2):
    print(kat)
```

**Pytanie E**

```python
import math
print(f"{math.sin(math.radians(30)):.2f}")
```

**Pytanie F**

```python
import math
print(math.floor(-1.2))
```

---

## 14. Rozwiązania i szczegółowe wyjaśnienia

> **Uwaga:** To część do sprawdzania własnej pracy. Najpierw rozwiąż zadania z rozdziałów 12 i 13.

### Odpowiedź 1

```python
import math

print(math.sqrt(16))
print(math.sqrt(25))
print(math.sqrt(81))
```

Wyniki to `4.0`, `5.0`, `9.0`. Funkcja `sqrt` zwraca `float`.

### Odpowiedź 2

```python
import math

print(f"{math.pi:.3f}")
print(7 ** 2)
```

Wyniki to `3.142` i `49`. `math.pi` jest wartością, a `7 ** 2` oblicza `7 × 7`.

### Odpowiedź 3

```text
-3
-2
7.000
```

`floor()` idzie w dół osi liczbowej, `ceil()` w górę, a `:.3f` pokazuje **trzy** miejsca po kropce.

### Odpowiedź 4

```python
import math

promien = 2
pole = math.pi * promien ** 2
obwod = 2 * math.pi * promien

print(f"Pole: {pole:.2f}")
print(f"Obwód: {obwod:.2f}")
```

Wynik: pole `12.57`, obwód `12.57`. **Uwaga:** tutaj te wyniki po zaokrągleniu są takie same, bo dla `r = 2` oba wzory dają `4π`. Nie jest tak dla każdego promienia!

### Odpowiedź 5

```python
import math

kat = 45
recznie = kat * math.pi / 180
funkcja = math.radians(kat)

print(f"{recznie:.4f}")
print(f"{funkcja:.4f}")
```

Oba wyniki: `0.7854`. `math.radians()` wykonuje właśnie odpowiednią zamianę jednostek.

### Odpowiedź 6

```python
przeciwlegly = 6
przylegly = 8
przeciwprostokatna = 10

sinus = przeciwlegly / przeciwprostokatna
cosinus = przylegly / przeciwprostokatna

print(sinus)
print(cosinus)
```

Wyniki: `0.6` i `0.8`. Liczymy stosunki długości boków dla wybranego kąta ostrego.

### Odpowiedź 7

```python
import math

print(f"Sinus z 60 radianów: {math.sin(60):.4f}")
print(f"Sinus z 60 stopni: {math.sin(math.radians(60)):.4f}")
```

Pierwszy wynik to około `-0.3048`, drugi `0.8660`. **Tylko drugi** liczy sinus z 60°: `math.radians(60)` wcześniej zamienia jednostkę.

### Odpowiedź 8

```python
import math

for kat in range(0, 91, 30):
    radiany = math.radians(kat)
    sinus = math.sin(radiany)
    cosinus = math.cos(radiany)
    print(f"{kat}°: sin={sinus:.4f}, cos={cosinus:.4f}")
```

`range(0, 91, 30)` generuje `0`, `30`, `60`, `90` — końcówka `91` jest wyłączona, ale `90` jeszcze się mieści.

### Odpowiedź 9

```python
import math

def cosinus_stopnie(kat):
    radiany = math.radians(kat)
    return math.cos(radiany)

print(f"{cosinus_stopnie(0):.4f}")
print(f"{cosinus_stopnie(60):.4f}")
```

Wyniki: `1.0000` i `0.5000`. Funkcja **zwraca** wynik; instrukcje `print()` wyświetlają go dopiero po wywołaniu funkcji.

### Odpowiedź 10

```python
import math

for kat in range(1, 4):
    sinus = math.sin(math.radians(kat))
    print(f"{kat}: {sinus:.4f}")
```

Zmiana pierwsza: `range(1, 4)` obejmuje `1`, `2`, `3`, a `range(1, 3)` obejmował tylko `1` i `2`. Zmiana druga: `math.radians(kat)` zamienia stopnie na radiany **przed** obliczeniem sinusa.

### Odpowiedź 11

```python
import math

for kat in range(10, 90, 10):
    radiany = math.radians(kat)
    sinus = math.sin(radiany)
    cosinus = math.cos(radiany)
    print(f"{kat}°: sin={sinus:.4f}, cos={cosinus:.4f}")
```

`range(10, 90, 10)` zaczyna od `10`, zwiększa kąt o `10` i kończy na `80`, ponieważ `90` jest wyłączone.

### Odpowiedź 12

1. `import math` udostępnia moduł z funkcjami trygonometrycznymi.
2. `range(1, 90)` daje wszystkie całkowite kąty od `1` do `89` włącznie; przy końcówce `89` zabrakłoby kąta `89`.
3. `math.sin()` przyjmuje radiany, a dane w zadaniu są w stopniach.
4. Zobaczymy dwie cyfry po kropce zamiast czterech. Same obliczenia sinusa pozostaną takie same.

### Odpowiedzi na pytania A–F

| Pytanie | Wynik | Dlaczego? |
|---|---|---|
| A | `6.0` | Pierwiastek z 36 to 6, a `sqrt()` zwraca `float`. |
| B | `16` | `2 ** 4` to `2 × 2 × 2 × 2`. |
| C | `90.0` | `π / 2` radianów to 90°. |
| D | `1`, a potem `3` | `range(1, 5, 2)` zwiększa liczbę o dwa. |
| E | `0.50` | Sinus z 30° to 0,5, pokazany z dwoma miejscami po kropce. |
| F | `-2` | `floor(-1.2)` idzie w dół osi liczbowej. |

### Odpowiedzi na krótkie pytania kontrolne z lekcji

- **A:** `math.sqrt(36)` to wywołanie funkcji; `math.pi` to wartość. Kropka wskazuje element modułu.
- **B:** `math.sqrt(64)` daje `8.0`, `3 ** 2` daje `9`; pierwiastkowanie i potęgowanie do kwadratu nie są tym samym.
- **C:** `7.000`; `floor(-1.2)` daje `-2`; `:.4f` zmienia sposób wyświetlania, nie wynik obliczeń.
- **D:** sinus `6 / 10 = 0.6`, cosinus `8 / 10 = 0.8`.
- **E:** `math.sin(60)` interpretuje `60` jako radiany; druga wersja zamienia 60° na radiany. `:.4f` pokazuje cztery miejsca po kropce.

---

## 15. Jedna kartka do powtórki

| Chcę zrobić… | Używam… | Na co uważam? |
|---|---|---|
| Skorzystać z narzędzi matematycznych | `import math` | Import musi nastąpić przed użyciem. |
| Wypisać π | `math.pi` | To wartość, bez `()`. |
| Obliczyć pierwiastek z 25 | `math.sqrt(25)` | Dla ujemnej liczby wystąpi błąd dziedziny. |
| Podnieść 2 do potęgi 3 | `2 ** 3` | Nie używaj `^`. |
| Obliczyć pole koła | `math.pi * r ** 2` | Najpierw kwadrat promienia. |
| Wyświetlić 2 miejsca po kropce | `f"{wynik:.2f}"` | Formatowanie nie zmienia wartości zmiennej. |
| Zaokrąglić w dół | `math.floor(x)` | Dla liczb ujemnych też w dół osi. |
| Zaokrąglić w górę | `math.ceil(x)` | Dla liczb ujemnych też w górę osi. |
| Zamienić 30° na radiany | `math.radians(30)` | Wymagane przed `sin` i `cos` dla stopni. |
| Zamienić radiany na stopnie | `math.degrees(x)` | To operacja odwrotna. |
| Policzyć sinus 30° | `math.sin(math.radians(30))` | Nie wpisuj samego `30` do `sin`. |
| Policzyć cosinus 60° | `math.cos(math.radians(60))` | Nie wpisuj samego `60` do `cos`. |
| Przejść przez kąty 1°–89° | `range(1, 90)` | Koniec zakresu jest wyłączony. |

## 16. Kiedy można uznać materiał za opanowany?

Nie musisz znać na pamięć długich wyników dziesiętnych. Wystarczy, że umiesz:

1. Wyjaśnić własnymi słowami `import math` i `math.pi`.
2. Pokazać różnicę między pierwiastkiem a potęgą.
3. Wyjaśnić różnicę między zaokrąglaniem i wyświetlaniem liczby.
4. Powiedzieć, czym różnią się stopnie od radianów.
5. Napisać bez zaglądania do rozwiązania program obliczający sinus 30°.
6. Rozszerzyć go pętlą na 1°–89°.
7. Prześledzić trzy pierwsze obroty pętli i wyjaśnić wartości zmiennych.

**Jeśli punkt 4 lub 5 nadal jest niejasny, wróć do rozdziałów 6–8.** To klucz tej lekcji. Nie chodzi o zapamiętywanie kodu, tylko o zrozumienie przepływu danych: **kąt w stopniach → kąt w radianach → sinus/cosinus → czytelny wynik**.

---

*Materiał dodatkowy do „Python od zera — Lekcja 6: Moduły i biblioteka `math`”. Przygotowany do samodzielnej pracy i korepetycji, z ćwiczeniami, rozwiązaniami i gotowymi plikami `.py`.*
