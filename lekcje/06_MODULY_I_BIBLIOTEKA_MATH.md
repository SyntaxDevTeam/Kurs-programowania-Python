# Python od zera — Lekcja 6

**Poziom:** nauka od podstaw  
**Temat:** moduły i biblioteka `math` — obliczenia matematyczne, sinus i cosinus  
**Czas:** około 60–90 minut (razem z ćwiczeniami; trudniejsze zadania możesz dokończyć później)  
**Potrzebujesz:** Pythona 3 oraz edytora, np. Thonny lub Visual Studio Code.

> **Jak pracować z lekcją?** Czytaj rozdziały po kolei. Każdy przykład przepisz do pliku `.py`, uruchom, a potem zmień wybraną wartość i sprawdź wynik. Zanim zajrzysz do rozwiązań, spróbuj samodzielnie wykonać zadania. Gotowe programy znajdziesz także w paczce ZIP. Nie musisz znać żadnego innego języka programowania.

## Czego nauczysz się w tej lekcji?

Po zakończeniu lekcji będziesz umieć:

- wyjaśnić, czym jest **moduł** i dlaczego używamy `import`;
- korzystać z funkcji i stałych dostępnych w module `math`;
- obliczać pierwiastki, potęgi, obwód i pole koła;
- rozróżniać `round()`, `math.floor()` i `math.ceil()`;
- zamieniać **stopnie na radiany** i radiany na stopnie;
- obliczać `math.sin()` i `math.cos()` dla podanego kąta;
- wyświetlać liczby z wybraną liczbą miejsc po przecinku;
- napisać tabelę sinusa i cosinusa dla kątów **od 1° do 89°**;
- wykrywać i poprawiać typowe błędy w programach matematycznych;
- rozwiązać 10 samodzielnych zadań wykorzystujących materiał z poprzednich lekcji.

---

## 1. Przypomnienie z poprzedniej lekcji

W lekcji 5 poznaliśmy **funkcje**. Funkcja to nazwany fragment programu, który możemy wielokrotnie uruchamiać.

```python
def pole_kwadratu(bok):
    return bok * bok

wynik = pole_kwadratu(5)
print(wynik)
```

**Wynik:**

```text
25
```

Przypomnijmy najważniejsze elementy:

- `def` rozpoczyna definicję własnej funkcji;
- `bok` jest parametrem funkcji;
- `5` jest argumentem podanym podczas wywołania;
- `return` oddaje wynik do miejsca, w którym wywołano funkcję;
- `print()` wyświetla wynik na ekranie.

Wyobraź sobie, że potrzebujesz policzyć pierwiastek kwadratowy, sinus, cosinus albo liczbę π. Mógłbyś próbować samodzielnie napisać odpowiednie funkcje, ale Python oferuje już sprawdzone narzędzia. Część z nich znajduje się w **module `math`**.

---

## 2. Czym jest moduł?

**Moduł** to plik z kodem Pythona, w którym znajdują się przydatne funkcje, wartości i inne elementy. Możesz go wykorzystać w swoim programie, zamiast pisać wszystko od początku.

Pomyśl o pudełku z narzędziami. Nie musisz samodzielnie budować młotka czy śrubokręta — wyjmujesz potrzebne narzędzie i korzystasz z niego. Moduł działa podobnie.

Do obliczeń matematycznych Python ma moduł o nazwie `math` (*mathematics* — matematyka).

### Pierwsze użycie `math`

```python
import math

print(math.pi)
```

Przykładowy wynik:

```text
3.141592653589793
```

**Wyjaśnienie linijka po linijce:**

1. `import math` — udostępnia w programie narzędzia znajdujące się w module `math`.
2. `math.pi` — oznacza liczbę π udostępnioną przez moduł.
3. `print(...)` — wyświetla tę wartość.

Kropka w `math.pi` oznacza w przybliżeniu: „weź `pi` z modułu `math`”. Tak samo będzie działać `math.sqrt()` czy `math.sin()`.

**Ważne:** `math` należy do standardowej biblioteki Pythona. W zwykłej instalacji Pythona 3 nie trzeba go osobno pobierać ani instalować.

### Moduł a biblioteka — proste rozróżnienie

- **Moduł:** jeden zestaw funkcji i wartości, który możemy zaimportować, np. `math`.
- **Biblioteka:** większy zbiór narzędzi programistycznych; standardowa biblioteka Pythona zawiera m.in. moduł `math`.

Na razie wystarczy zapamiętać: gdy chcesz użyć funkcji matematycznych z `math`, zacznij od `import math`.

---

## 3. Importowanie funkcji — trzy sposoby

Najczytelniejszy dla początkującego sposób to:

```python
import math

print(math.sqrt(81))
```

**Wynik:**

```text
9.0
```

Możesz spotkać również inne zapisy.

### Import jednej funkcji

```python
from math import sqrt

print(sqrt(81))
```

Tutaj importujemy tylko funkcję `sqrt`, więc nie wpisujemy przed nią `math.`.

### Import z krótszą nazwą

```python
import math as m

print(m.sqrt(81))
```

Słowo `as` pozwala nadać modułowi inną nazwę, tutaj `m`.

**W tym kursie będziemy stosować `import math` i zapisy typu `math.sqrt()`**. Od razu widać wtedy, skąd pochodzi dana funkcja.

### Uwaga: nie każda funkcja wymaga `math`

Niektóre funkcje są już wbudowane w Pythona:

```python
print(abs(-7))
print(round(3.14159, 2))
print(max(4, 9))
```

Wynik:

```text
7
3.14
9
```

`abs()`, `round()` i `max()` działają bez `import math`. Natomiast `math.sqrt()` i `math.sin()` wymagają importu modułu.

---

## 4. Liczba π i obliczenia związane z kołem

Liczba π (*pi*) ma w przybliżeniu wartość **3,14159**. Pojawia się w wielu wzorach związanych z okręgami i kołami.

Przypomnijmy dwa wzory:

- obwód okręgu: **2 · π · r**;
- pole koła: **π · r²**.

Symbol `r` oznacza promień.

### Przykład: obwód okręgu

```python
import math

promien = 3
obwod = 2 * math.pi * promien

print(obwod)
```

Wynik będzie wynosić około:

```text
18.84955592153876
```

Program wykonuje kolejno mnożenie `2 * math.pi * 3`, a potem pokazuje wynik.

### Przykład: pole koła

```python
import math

promien = 3
pole = math.pi * promien ** 2

print(f"Pole koła: {pole:.2f}")
```

Wynik:

```text
Pole koła: 28.27
```

**Co znaczy `** 2`?** To podniesienie do kwadratu. `3 ** 2` daje `9`.

**Co znaczy `:.2f`?** To zapis, który wyświetla liczbę z dwoma miejscami po przecinku. Omówimy go dokładniej w rozdziale 10.

### Minićwiczenie

Zmień `promien = 3` na `promien = 5`. Czy pole zwiększy się dokładnie o tyle samo co promień? Sprawdź, jak działa podnoszenie do kwadratu.

---

## 5. Pierwiastki i potęgowanie

### Potęgowanie za pomocą `**`

W Pythonie zapis:

```python
print(2 ** 3)
print(5 ** 2)
```

zwróci:

```text
8
25
```

`2 ** 3` oznacza **2 · 2 · 2**, czyli 8.

### Pierwiastek kwadratowy: `math.sqrt()`

```python
import math

print(math.sqrt(25))
print(math.sqrt(2))
```

Wynik (druga wartość została tu skrócona):

```text
5.0
1.4142135623730951
```

Pierwiastek kwadratowy z 25 to 5, ponieważ **5 · 5 = 25**.

Zauważ, że `math.sqrt(25)` zwraca `5.0`, czyli liczbę zmiennoprzecinkową (`float`). Matematycznie to ta sama wartość co 5.

### A co z `math.pow()`?

```python
import math

print(math.pow(2, 3))
```

Wynik:

```text
8.0
```

Funkcja `math.pow(2, 3)` także oblicza potęgę. Na razie do zwykłego potęgowania **wygodniej używać `**`**.

### Uważaj na liczby ujemne

```python
import math

liczba = -9

if liczba >= 0:
    print(math.sqrt(liczba))
else:
    print("Nie obliczamy pierwiastka z liczby ujemnej w tym przykładzie.")
```

Wynik:

```text
Nie obliczamy pierwiastka z liczby ujemnej w tym przykładzie.
```

`math.sqrt(-9)` zgłosiłoby `ValueError`. W zwykłych liczbach rzeczywistych nie ma pierwiastka kwadratowego z liczby ujemnej. Istnieją liczby zespolone, ale ich nie omawiamy w tej lekcji.

---

## 6. Zaokrąglanie liczb: `round()`, `floor()` i `ceil()`

Czasami potrzebujemy wyniku bez części ułamkowej lub z określoną dokładnością.

```python
import math

liczba = 4.7

print(round(liczba))
print(math.floor(liczba))
print(math.ceil(liczba))
```

Wynik:

```text
5
4
5
```

Co oznaczają te nazwy?

| Zapis | Działanie | Przykład dla `4.7` |
|---|---|---|
| `round(x)` | zaokrąglenie do najbliższej liczby całkowitej, z pewną zasadą dla połówek | `5` |
| `math.floor(x)` | zaokrąglenie **w dół** | `4` |
| `math.ceil(x)` | zaokrąglenie **w górę** | `5` |

Szczególnie ważne są wartości ujemne:

```python
import math

print(math.floor(-2.3))
print(math.ceil(-2.3))
```

Wynik:

```text
-3
-2
```

**Dlaczego `floor(-2.3)` to `-3`?** Ponieważ `-3` znajduje się na osi liczbowej niżej niż `-2.3`. „W dół” nie oznacza po prostu usuwania części ułamkowej.

### Uwaga na `round()` przy połówkach

```python
print(round(2.5))
print(round(3.5))
```

Wynik:

```text
2
4
```

Python przy dokładnych wartościach kończących się na `.5` stosuje zasadę **zaokrąglania do najbliższej liczby parzystej**. Na razie zapamiętaj, że `round()` nie zawsze zaokrągla `.5` w górę.

### Kiedy użyć `ceil()`?

Załóżmy, że jedna paczka mieści 6 zeszytów, a trzeba zapakować 20 zeszytów:

```python
import math

zeszyty = 20
na_paczke = 6
liczba_paczek = math.ceil(zeszyty / na_paczke)

print(liczba_paczek)
```

**Wynik:** `4` — trzy paczki nie wystarczą.

---

## 7. Stopnie i radiany — niezbędne przed sinusem

Z lekcji matematyki znasz prawdopodobnie kąty wyrażone w **stopniach**:

- kąt prosty ma `90°`;
- kąt półpełny ma `180°`;
- pełny obrót ma `360°`.

W obliczeniach trygonometrycznych często używa się jednak **radianów**. To inny sposób mierzenia kąta.

Najważniejsza zależność brzmi:

**180° = π radianów**

A zatem:

**90° = π / 2 radianów**

**30° = π / 6 radianów**

Nie trzeba na razie zapamiętywać wszystkich przeliczeń. Python potrafi obliczyć je za nas.

### Zamiana stopni na radiany: `math.radians()`

```python
import math

kat_stopnie = 90
kat_radiany = math.radians(kat_stopnie)

print(kat_radiany)
```

Wynik:

```text
1.5707963267948966
```

Ta liczba to w przybliżeniu π / 2.

### Zamiana radianów na stopnie: `math.degrees()`

```python
import math

print(math.degrees(math.pi))
```

Wynik:

```text
180.0
```

### Jak działa przelicznik?

Wzory matematyczne są następujące:

- radiany = stopnie · π / 180;
- stopnie = radiany · 180 / π.

Python wykonuje je za pomocą `math.radians()` i `math.degrees()`. Używaj tych funkcji, bo wtedy łatwiej unikniesz pomyłki.

### Bardzo ważna pułapka

`math.sin()` i `math.cos()` przyjmują **radiany, a nie stopnie**.

Niepoprawny pomysł:

```python
import math

print(math.sin(30))  # To sinus z 30 RADIANÓW, nie z 30 stopni!
```

Poprawnie dla 30 stopni:

```python
import math

kat = math.radians(30)
print(math.sin(kat))
```

Wynik jest bliski `0.5`.

---

## 8. Sinus i cosinus — pierwsze obliczenia

Sinus i cosinus to **funkcje trygonometryczne**. W szkole spotykamy je m.in. przy trójkątach prostokątnych i obliczeniach związanych z kątami.

Dla kąta 30° znamy wartości:

- `sin(30°) = 0,5`;
- `cos(30°) ≈ 0,8660`.

W Pythonie obliczamy je tak:

```python
import math

kat_stopnie = 30
kat_radiany = math.radians(kat_stopnie)

sinus = math.sin(kat_radiany)
cosinus = math.cos(kat_radiany)

print(f"Sinus: {sinus:.4f}")
print(f"Cosinus: {cosinus:.4f}")
```

Wynik:

```text
Sinus: 0.5000
Cosinus: 0.8660
```

### Co robi każda linijka?

1. `import math` — udostępnia funkcje matematyczne.
2. `kat_stopnie = 30` — zapisuje kąt, który znamy z zadania.
3. `math.radians(kat_stopnie)` — przelicza stopnie na radiany.
4. `math.sin(kat_radiany)` — oblicza sinus tego kąta.
5. `math.cos(kat_radiany)` — oblicza cosinus tego kąta.
6. `print(...)` — wyświetla wyniki z czterema miejscami po przecinku.

### Sprawdź jeszcze 0°, 45° i 90°

```python
import math

for kat in [0, 45, 90]:
    radiany = math.radians(kat)
    sinus = math.sin(radiany)
    cosinus = math.cos(radiany)
    print(f"{kat}°: sin = {sinus:.4f}, cos = {cosinus:.4f}")
```

Wynik:

```text
0°: sin = 0.0000, cos = 1.0000
45°: sin = 0.7071, cos = 0.7071
90°: sin = 1.0000, cos = 0.0000
```

**Uwaga:** komputer zapisuje takie liczby z ograniczoną dokładnością. `math.cos(math.radians(90))` może zwrócić bardzo małą liczbę, np. `6.123...e-17`, zamiast dokładnego zera. Przy wyświetlaniu do czterech miejsc po przecinku zobaczysz `0.0000`.

Dla każdego rzeczywistego kąta wartości sinusa i cosinusa mieszczą się w przedziale od `-1` do `1`.

---

## 9. Sinus i cosinus we własnej funkcji

Wróćmy do lekcji 5. Możemy napisać funkcję, która przyjmuje kąt w stopniach i zwraca jego sinus:

```python
import math

def oblicz_sinus(kat_stopnie):
    kat_radiany = math.radians(kat_stopnie)
    return math.sin(kat_radiany)

wynik = oblicz_sinus(30)
print(f"Wynik: {wynik:.2f}")
```

Wynik:

```text
Wynik: 0.50
```

Możemy także utworzyć drugą funkcję:

```python
import math

def oblicz_cosinus(kat_stopnie):
    return math.cos(math.radians(kat_stopnie))

print(f"{oblicz_cosinus(60):.2f}")
```

Wynik:

```text
0.50
```

**Dlaczego używamy `return`, a nie `print()`?** Ponieważ wynik funkcji możemy później wykorzystać w innych działaniach. `print()` tylko go wyświetla.

---

## 10. Wyświetlanie wyników: miejsca po przecinku

W zadaniach matematycznych często trzeba pokazać wynik z dokładnością do dwóch, trzech albo czterech miejsc po przecinku.

```python
liczba = 3.14159265

print(f"{liczba:.2f}")
print(f"{liczba:.3f}")
print(f"{liczba:.4f}")
```

Wynik:

```text
3.14
3.142
3.1416
```

Zapis `:.4f` oznacza, że przy wyświetlaniu otrzymamy **cztery cyfry po kropce dziesiętnej**.

### Czy to zmienia wartość zmiennej?

Nie. Formatowanie wpływa na **tekst, który pokazujemy**, a nie na liczbę przechowywaną w zmiennej.

```python
liczba = 3.14159265

print(f"{liczba:.2f}")
print(liczba)
```

Wynik:

```text
3.14
3.14159265
```

### Ładne kolumny tekstowe

W tabelach możesz spotkać zapis `:>6` albo `:>9.4f`:

```python
kat = 5
sinus = 0.0871557427

print(f"{kat:>4} | {sinus:>9.4f}")
```

Wynik:

```text
   5 |    0.0872
```

- `>4` — wyrównaj tekst do prawej w polu szerokim na co najmniej 4 znaki;
- `>9.4f` — wyrównaj liczbę do prawej w polu o szerokości co najmniej 9 znaków i pokaż 4 miejsca po przecinku.

Nie musisz od razu zapamiętywać tego formatu. Użyj go, gdy chcesz, aby kolumny w tabeli wyglądały równo.

---
## 11. Tabele wyników — połączenie `for` z `math`

Pamiętasz z lekcji 3 pętlę `for` i funkcję `range()`?

```python
for liczba in range(1, 5):
    print(liczba)
```

Wynik:

```text
1
2
3
4
```

`range(1, 5)` zaczyna od 1 i kończy **przed** 5.

Jeżeli chcemy wypisać wszystkie kąty od 1° do 89°, zapisujemy:

```python
for kat in range(1, 90):
    print(kat)
```

Pierwszy kąt będzie równy `1`, a ostatni `89`.

### Tabela dla pierwszych pięciu kątów

```python
import math

print("Kąt | Sinus  | Cosinus")
print("-----------------------")

for kat in range(1, 6):
    radiany = math.radians(kat)
    sinus = math.sin(radiany)
    cosinus = math.cos(radiany)

    print(f"{kat:>3} | {sinus:.4f} | {cosinus:.4f}")
```

Wynik:

```text
Kąt | Sinus  | Cosinus
-----------------------
  1 | 0.0175 | 0.9998
  2 | 0.0349 | 0.9994
  3 | 0.0523 | 0.9986
  4 | 0.0698 | 0.9976
  5 | 0.0872 | 0.9962
```

**Dlaczego obliczenia są wewnątrz pętli?** Bo mają wykonać się osobno dla każdego kąta. Gdybyśmy wyliczyli `radiany`, `sinus` i `cosinus` przed pętlą, dla wszystkich wierszy mogłyby pojawić się te same wartości.

### Co zmienić, aby otrzymać 89 wierszy?

Wystarczy zamienić:

```python
for kat in range(1, 6):
    print(kat)
```

na:

```python
for kat in range(1, 90):
    print(kat)
```

Nie trzeba dopisywać 84 kolejnych obliczeń. Właśnie po to stosujemy pętle.

---

## 12. Projekt główny — sinus i cosinus dla kątów od 1° do 89°

To pełne rozwiązanie zadania szkolnego: **napisz program, który wyświetli sinus i cosinus kolejnych kątów od 1° do 89°, z dokładnością do czterech miejsc po przecinku**.

### Krok 1: przygotuj moduł

```python
import math
```

Bez tej linijki użycie `math.sin()` zakończy się błędem.

### Krok 2: utwórz nagłówek tabeli

```python
print("Kąt |    Sinus |  Cosinus")
print("-------------------------")
```

Nagłówek pomaga zrozumieć, co oznacza każda kolumna.

### Krok 3: uruchom pętlę

```python
for kat in range(1, 90):
    print(kat)
```

Pętla uruchomi się 89 razy. Dla kolejnych obiegów `kat` przyjmie wartości `1`, `2`, `3`, ..., `89`.

### Krok 4: zamień stopnie na radiany

```python
import math

for kat in range(1, 90):
    radiany = math.radians(kat)
```

Ta linijka jest niezbędna, ponieważ `sin()` i `cos()` oczekują radianów.

### Krok 5: oblicz i wypisz wyniki

```python
import math

for kat in range(1, 90):
    radiany = math.radians(kat)
    sinus = math.sin(radiany)
    cosinus = math.cos(radiany)
    print(f"{kat:>3} | {sinus:>8.4f} | {cosinus:>8.4f}")
```

### Cały program

Skopiuj poniższy kod do pliku `06_tabela_sin_cos_1_89.py`:

```python
import math

print("Kąt |    Sinus |  Cosinus")
print("-------------------------")

for kat in range(1, 90):
    radiany = math.radians(kat)
    sinus = math.sin(radiany)
    cosinus = math.cos(radiany)

    print(f"{kat:>3} | {sinus:>8.4f} | {cosinus:>8.4f}")
```

**Fragment wyniku:**

```text
Kąt |    Sinus |  Cosinus
-------------------------
  1 |   0.0175 |   0.9998
  2 |   0.0349 |   0.9994
  3 |   0.0523 |   0.9986
...
 87 |   0.9986 |   0.0523
 88 |   0.9994 |   0.0349
 89 |   0.9998 |   0.0175
```

W rzeczywistym programie zamiast `...` pojawią się wszystkie pozostałe wiersze.

### Jak sprawdzić, czy wynik ma sens?

Dla kątów pomiędzy 1° a 89°:

- sinus rośnie od wartości bliskiej `0` do wartości bliskiej `1`;
- cosinus maleje od wartości bliskiej `1` do wartości bliskiej `0`;
- dla 45° wartości sinusa i cosinusa są takie same (w przybliżeniu `0.7071`).

Jeśli twój program pokazuje zupełnie inne liczby, sprawdź przede wszystkim, czy **przeliczasz stopnie na radiany**.

### Samodzielne rozszerzenie projektu

Zmień kod tak, by wyświetlał tylko kąty **10°, 20°, 30°, ..., 80°**. Podpowiedź: `range()` może otrzymać trzeci argument określający krok.

```python
for kat in range(10, 90, 10):
    print(kat)
```

---

## 13. Drugi mini-projekt — kalkulator pierwiastków

To ćwiczenie przypomina obsługę błędnych danych z lekcji 5.

**Cel:** poproś użytkownika o liczbę, oblicz jej pierwiastek kwadratowy i nie dopuszczaj do zakończenia programu z błędem, jeśli użytkownik wpisze literę albo liczbę ujemną.

```python
import math

try:
    liczba = float(input("Podaj liczbę nieujemną: "))

    if liczba < 0:
        print("Błąd: liczba nie może być ujemna.")
    else:
        wynik = math.sqrt(liczba)
        print(f"Pierwiastek: {wynik:.3f}")
except ValueError:
    print("Błąd: wpisz poprawną liczbę.")
```

**Przykładowe uruchomienie:**

```text
Podaj liczbę nieujemną: 49
Pierwiastek: 7.000
```

**Dwa kolejne przypadki:**

```text
Podaj liczbę nieujemną: -4
Błąd: liczba nie może być ujemna.
```

```text
Podaj liczbę nieujemną: kot
Błąd: wpisz poprawną liczbę.
```

Widzisz tu kilka znanych już elementów:

- `input()` pobiera tekst od użytkownika;
- `float()` zamienia ten tekst na liczbę;
- `try` i `except ValueError` obsługują błędne dane;
- `if` wybiera odpowiednią ścieżkę działania;
- `math.sqrt()` oblicza pierwiastek.

W ten sposób zaczynamy łączyć wiedzę z kilku lekcji w jeden użyteczny program.

---

## 14. Typowe błędy początkujących

### Błąd A — brak `import math`

Niepoprawnie:

```python
# print(math.sqrt(9))  # NameError: math nie zostało zaimportowane.
```

Poprawnie:

```python
import math
print(math.sqrt(9))
```

### Błąd B — stopnie podane bezpośrednio do `math.sin()`

Niepoprawnie dla kąta 30°:

```python
import math

print(math.sin(30))
```

Python potraktuje 30 jako radiany.

Poprawnie:

```python
import math

print(math.sin(math.radians(30)))
```

### Błąd C — użycie złego zakresu pętli

```python
for kat in range(1, 89):
    print(kat)
```

Ten program zakończy się na **88**, a nie na 89.

Poprawnie:

```python
for kat in range(1, 90):
    print(kat)
```

### Błąd D — zapomniane nawiasy przy funkcji

Niepoprawnie:

```python
import math

# print(math.sqrt)  # Wyświetla obiekt funkcji, a nie pierwiastek.
```

Poprawnie:

```python
import math

print(math.sqrt(36))
```

### Błąd E — próba obliczenia pierwiastka z liczby ujemnej

Niepoprawnie:

```python
import math

# print(math.sqrt(-4))  # ValueError
```

Poprawnie: sprawdź najpierw, czy liczba jest nieujemna, jak w rozdziale 13.

### Błąd F — mylenie `math.floor()` z obcięciem części po przecinku

```python
import math

print(math.floor(-2.8))
```

Wynik:

```text
-3
```

`floor()` wybiera największą liczbę całkowitą nieprzekraczającą argumentu — również dla liczb ujemnych.

### Błąd G — oczekiwanie idealnie dokładnego wyniku

```python
import math

print(math.cos(math.radians(90)))
```

Możesz zobaczyć liczbę bardzo bliską zeru, np. `6.123233995736766e-17`. To nie jest błąd wzoru. Tak wygląda efekt ograniczonej precyzji liczb zmiennoprzecinkowych.

Jeśli chcesz ładnie wyświetlić wartość:

```python
import math

wynik = math.cos(math.radians(90))
print(f"{wynik:.4f}")
```

Wynik:

```text
0.0000
```

**Na przyszłość:** do sprawdzania, czy dwie liczby zmiennoprzecinkowe są niemal równe, istnieje `math.isclose()`. Na tym etapie wystarczy wiedzieć, że wyniki obliczeń mogą zawierać niewielkie błędy zaokrągleń.

---

## 15. Dobre nawyki i miniściąga

1. Umieszczaj `import math` na początku pliku.
2. Używaj czytelnych nazw, np. `kat_stopnie`, `kat_radiany`, `promien`.
3. Przeliczaj kąty na radiany **zanim** użyjesz `math.sin()` lub `math.cos()`.
4. W pętlach pamiętaj, że górna granica `range()` jest wyłączona.
5. Wyświetlaj tylko tyle miejsc po przecinku, ile wymaga zadanie.
6. Sprawdzaj dane wejściowe, jeśli użytkownik może wpisać błędną wartość.

### Miniściąga do przepisania

```python
import math

# Stałe i podstawowe działania:
print(math.pi)
print(math.sqrt(16))
print(3 ** 2)

# Zaokrąglanie:
print(round(3.14159, 2))
print(math.floor(3.9))
print(math.ceil(3.1))

# Stopnie i radiany:
print(math.radians(180))
print(math.degrees(math.pi))

# Sinus i cosinus 30 stopni:
kat = math.radians(30)
print(math.sin(kat))
print(math.cos(kat))
```

---

## 16. Sprawdź, czy rozumiesz najważniejsze pojęcia

Przed przejściem do zadań odpowiedz własnymi słowami:

1. Po co w programie wpisujemy `import math`?
2. Czym różni się `math.sqrt(49)` od `49 ** 2`?
3. Dlaczego `math.sin(30)` nie oznacza sinusa z 30°?
4. Co zwróci `math.ceil(2.1)`?
5. Ile razy wykona się `for kat in range(1, 90)`?
6. Co oznacza zapis `:.4f` w f-stringu?
7. Dlaczego w tabeli sinusa i cosinusa obliczenia znajdują się wewnątrz pętli?

Jeśli nie potrafisz jeszcze odpowiedzieć na któreś z pytań, wróć do odpowiedniego rozdziału. To normalny element nauki.

---

## 17. Zadania do samodzielnego wykonania

**Instrukcja:** każde zadanie zapisz w osobnym pliku `.py`. Spróbuj najpierw samodzielnie. Rozwiązania znajdują się dopiero w rozdziale 19. Zadania 1–3 są łatwe, 4–7 średnie, a 8–10 trudniejsze.

### Zadanie 1 — Obwód okręgu (łatwe)

Napisz program, który pobiera od użytkownika **promień okręgu** i oblicza jego obwód ze wzoru `2 * π * r`. Użyj `math.pi`. Wyświetl wynik z dwoma miejscami po przecinku.

**Przykład:** dla promienia `3` obwód wynosi około `18.85`.

**Podpowiedź:** `float(input(...))` i `f"{wynik:.2f}"`.

### Zadanie 2 — Pole koła (łatwe)

Poproś użytkownika o promień, a następnie wyświetl pole koła. Wykorzystaj `math.pi` oraz operator `**`. Jeśli promień jest ujemny, pokaż odpowiedni komunikat.

**Przykład:** dla promienia `2` pole wynosi około `12.57`.

### Zadanie 3 — Pierwiastek (łatwe)

Pobierz liczbę nieujemną i wyświetl jej pierwiastek kwadratowy. Gdy liczba jest ujemna, poinformuj, że nie można przeprowadzić tego obliczenia w zbiorze liczb rzeczywistych.

**Przykład:** dla `81` wynik to `9.0`.

### Zadanie 4 — Trzy sposoby zaokrąglania (średnie)

Pobierz jedną liczbę i wypisz:

- wynik `round(liczba)`;
- wynik `math.floor(liczba)`;
- wynik `math.ceil(liczba)`.

Sprawdź, co dzieje się dla `-2.3`. Czy wyniki są takie same?

### Zadanie 5 — Zamiana stopni na radiany (średnie)

Napisz program, który pobiera kąt w stopniach i wyświetla go w radianach z dokładnością do czterech miejsc po przecinku.

**Przykład:** `180°` to około `3.1416` radianów.

### Zadanie 6 — Sinus i cosinus wybranego kąta (średnie)

Pobierz od użytkownika kąt w stopniach. Wypisz jego sinus i cosinus z dokładnością do czterech miejsc po przecinku.

**Przykład:** dla `60°` sinus to około `0.8660`, a cosinus około `0.5000`.

**Podpowiedź:** koniecznie użyj `math.radians()`.

### Zadanie 7 — Dwie własne funkcje (średnie)

Napisz dwie funkcje:

- `oblicz_pole(promien)` — zwraca pole koła;
- `oblicz_obwod(promien)` — zwraca obwód okręgu.

Wywołaj obie funkcje dla promienia `4` i wypisz ich wyniki do dwóch miejsc po przecinku.

**Uwaga:** funkcje mają **zwracać wynik przez `return`**, nie wyświetlać go.

### Zadanie 8 — Tabela co 15 stopni (trudniejsze)

Wypisz tabelę sinusa i cosinusa dla kątów:

`0°, 15°, 30°, 45°, 60°, 75°, 90°`.

Wyniki pokaż z czterema miejscami po przecinku. Wykorzystaj **pętlę `for`** z krokiem 15.

**Podpowiedź:** `range(0, 91, 15)`.

### Zadanie 9 — Znajdź kąty (trudniejsze)

Przejdź przez wszystkie całkowite kąty od 1° do 89°. Wypisz tylko te, dla których sinus jest **większy od 0.9**. Na końcu wyświetl liczbę znalezionych kątów.

**Podpowiedź:** potrzebujesz `for`, `if` oraz licznika.

### Zadanie 10 — Tabela dla wybranego przedziału (trudniejsze)

Napisz program, który:

1. pobiera od użytkownika dwa **całkowite** kąty: początkowy i końcowy;
2. sprawdza, czy oba mieszczą się w przedziale **od 0° do 90°**;
3. sprawdza, czy kąt początkowy nie jest większy od końcowego;
4. wyświetla tabelę sinusa i cosinusa dla wszystkich całkowitych kątów **łącznie z obiema granicami**;
5. obsługuje wpisanie tekstu zamiast liczby przez `try` i `except ValueError`.

**Przykład:** dla granic `29` i `31` program powinien pokazać trzy wiersze: dla 29°, 30° i 31°.

**Podpowiedź:** `range(poczatek, koniec + 1)`.

---

## 18. Co wyświetli ten program? — sprawdź rozumienie

**Nie uruchamiaj od razu kodu!** Spróbuj przewidzieć wynik, a dopiero później porównaj odpowiedzi z rozdziałem 20.

### Pytanie 1

```python
import math
print(math.sqrt(49))
```

### Pytanie 2

```python
import math
print(math.floor(-2.1))
```

### Pytanie 3

```python
for kat in range(1, 4):
    print(kat)
```

### Pytanie 4

```python
liczba = 0.123456
print(f"{liczba:.2f}")
```

### Pytanie 5

```python
import math
print(math.degrees(math.pi))
```

### Pytanie 6

```python
import math
wynik = math.sin(math.radians(30))
print(f"{wynik:.2f}")
```

---
## 19. Rozwiązania zadań — zajrzyj po samodzielnej próbie

Poniżej znajdziesz **jedne z możliwych rozwiązań**. Ten sam problem często da się rozwiązać na kilka sposobów. Najważniejsze, aby program działał poprawnie i abyś rozumiał każdą jego linijkę.

### Rozwiązanie 1 — Obwód okręgu

```python
import math

promien = float(input("Podaj promień: "))
obwod = 2 * math.pi * promien

print(f"Obwód okręgu: {obwod:.2f}")
```

**Wyjaśnienie:** pobieramy promień jako `float`, korzystamy ze wzoru `2 * π * r`, a następnie wyświetlamy wynik z dokładnością do dwóch miejsc po przecinku. W praktycznym programie warto też odrzucić promienie ujemne, tak jak w zadaniu 2.

### Rozwiązanie 2 — Pole koła

```python
import math

promien = float(input("Podaj promień: "))

if promien < 0:
    print("Promień nie może być ujemny.")
else:
    pole = math.pi * promien ** 2
    print(f"Pole koła: {pole:.2f}")
```

**Wyjaśnienie:** najpierw sprawdzamy warunek `promien < 0`. Dla promienia nieujemnego obliczamy `π * r²`.

### Rozwiązanie 3 — Pierwiastek

```python
import math

liczba = float(input("Podaj liczbę: "))

if liczba < 0:
    print("Nie można obliczyć pierwiastka rzeczywistego z liczby ujemnej.")
else:
    print(math.sqrt(liczba))
```

**Wyjaśnienie:** program wywołuje `math.sqrt()` tylko wtedy, gdy liczba nie jest ujemna. Jeśli chcesz dodatkowo obsłużyć litery wpisane zamiast liczby, wykorzystaj `try` i `except` z rozdziału 13.

### Rozwiązanie 4 — Trzy sposoby zaokrąglania

```python
import math

liczba = float(input("Podaj liczbę: "))

print(f"round: {round(liczba)}")
print(f"floor: {math.floor(liczba)}")
print(f"ceil: {math.ceil(liczba)}")
```

**Przykładowy wynik dla `-2.3`:**

```text
round: -2
floor: -3
ceil: -2
```

**Wyjaśnienie:** `floor` wybiera liczbę całkowitą nie większą od podanej, `ceil` — nie mniejszą, a `round` zaokrągla do najbliższej (dla dokładnej połowy obowiązuje reguła parzystości).

### Rozwiązanie 5 — Zamiana stopni na radiany

```python
import math

stopnie = float(input("Podaj kąt w stopniach: "))
radiany = math.radians(stopnie)

print(f"Radiany: {radiany:.4f}")
```

**Przykładowy wynik dla `180`:**

```text
Radiany: 3.1416
```

**Wyjaśnienie:** `math.radians()` wykonuje przeliczenie `stopnie * π / 180`.

### Rozwiązanie 6 — Sinus i cosinus wybranego kąta

```python
import math

kat_stopnie = float(input("Podaj kąt w stopniach: "))
kat_radiany = math.radians(kat_stopnie)

sinus = math.sin(kat_radiany)
cosinus = math.cos(kat_radiany)

print(f"Sinus: {sinus:.4f}")
print(f"Cosinus: {cosinus:.4f}")
```

**Przykładowy wynik dla `60`:**

```text
Sinus: 0.8660
Cosinus: 0.5000
```

**Wyjaśnienie:** stopnie zamieniamy na radiany tylko raz i otrzymaną wartość wykorzystujemy dwukrotnie.

### Rozwiązanie 7 — Dwie własne funkcje

```python
import math

def oblicz_pole(promien):
    return math.pi * promien ** 2

def oblicz_obwod(promien):
    return 2 * math.pi * promien

promien = 4

pole = oblicz_pole(promien)
obwod = oblicz_obwod(promien)

print(f"Pole: {pole:.2f}")
print(f"Obwód: {obwod:.2f}")
```

Wynik:

```text
Pole: 50.27
Obwód: 25.13
```

**Wyjaśnienie:** każda funkcja ma jedno zadanie i oddaje wynik przez `return`. Wyświetlanie odbywa się poza funkcjami.

### Rozwiązanie 8 — Tabela co 15 stopni

```python
import math

print("Kąt |   Sinus | Cosinus")

for kat in range(0, 91, 15):
    radiany = math.radians(kat)
    sinus = math.sin(radiany)
    cosinus = math.cos(radiany)

    print(f"{kat:>3} | {sinus:>7.4f} | {cosinus:>7.4f}")
```

**Wyjaśnienie:** `range(0, 91, 15)` generuje kolejno `0, 15, 30, 45, 60, 75, 90`. Gdybyśmy wpisali `90` zamiast `91`, pętla zakończyłaby się na 75.

### Rozwiązanie 9 — Znajdź kąty

```python
import math

licznik = 0

for kat in range(1, 90):
    sinus = math.sin(math.radians(kat))

    if sinus > 0.9:
        print(kat)
        licznik += 1

print(f"Liczba znalezionych kątów: {licznik}")
```

**Wyjaśnienie:** dla każdego kąta obliczamy sinus. Jeżeli jest większy od `0.9`, wypisujemy ten kąt i zwiększamy licznik. Program powinien znaleźć **25 kątów: od 65° do 89°**.

### Rozwiązanie 10 — Tabela dla wybranego przedziału

```python
import math

try:
    poczatek = int(input("Podaj kąt początkowy (0–90): "))
    koniec = int(input("Podaj kąt końcowy (0–90): "))

    if poczatek < 0 or poczatek > 90 or koniec < 0 or koniec > 90:
        print("Błąd: kąty muszą należeć do przedziału od 0° do 90°.")
    elif poczatek > koniec:
        print("Błąd: kąt początkowy nie może być większy od końcowego.")
    else:
        print("Kąt |   Sinus | Cosinus")

        for kat in range(poczatek, koniec + 1):
            radiany = math.radians(kat)
            sinus = math.sin(radiany)
            cosinus = math.cos(radiany)

            print(f"{kat:>3} | {sinus:>7.4f} | {cosinus:>7.4f}")
except ValueError:
    print("Błąd: wpisz całkowite liczby, np. 20 i 30.")
```

**Wyjaśnienie:**

1. `int(input(...))` pobiera całkowite kąty.
2. `try` i `except ValueError` zabezpieczają program przed literami i ułamkami podanymi w niepoprawnym formacie.
3. `if` i `elif` osobno sprawdzają granice przedziału oraz kolejność kątów.
4. `range(poczatek, koniec + 1)` obejmuje **również kąt końcowy**.
5. W każdej iteracji najpierw zamieniamy stopnie na radiany, a później obliczamy sinus i cosinus.

**Przykładowy wynik dla przedziału 29–31:**

```text
Kąt |   Sinus | Cosinus
 29 |  0.4848 |  0.8746
 30 |  0.5000 |  0.8660
 31 |  0.5150 |  0.8572
```

**Ważne:** powyższą kontrolę można też zapisać jako jeden czytelny warunek:

```python
if not (0 <= poczatek <= koniec <= 90):
    print("Błędny przedział.")
```

Na tym etapie obie metody są poprawne; wybieraj tę, którą łatwiej Ci zrozumieć.

---

## 20. Odpowiedzi: „Co wyświetli ten program?”

1. **`7.0`** — pierwiastek kwadratowy z 49 to 7, a `math.sqrt()` zwraca `float`.
2. **`-3`** — `math.floor(-2.1)` zaokrągla w dół na osi liczbowej.
3. **Trzy wiersze: `1`, `2`, `3`** — `range(1, 4)` nie obejmuje liczby 4.
4. **`0.12`** — zapis `:.2f` pokazuje dwie cyfry po kropce.
5. **`180.0`** — π radianów to 180 stopni.
6. **`0.50`** — sinus 30° wynosi około 0,5, a format wyświetla dwie cyfry po kropce.

---

## 21. Słowniczek najważniejszych pojęć

| Pojęcie | Co oznacza? |
|---|---|
| **Moduł** | Zestaw gotowych narzędzi programistycznych, które można zaimportować. |
| **`import`** | Polecenie udostępniające moduł w programie. |
| **`math`** | Standardowy moduł do obliczeń matematycznych. |
| **`math.pi`** | Przybliżona wartość liczby π. |
| **Potęgowanie** | Wielokrotne mnożenie liczby przez samą siebie, np. `2 ** 3`. |
| **`math.sqrt()`** | Pierwiastek kwadratowy. |
| **`math.floor()`** | Zaokrąglenie w dół do liczby całkowitej. |
| **`math.ceil()`** | Zaokrąglenie w górę do liczby całkowitej. |
| **Stopień** | Jednostka miary kąta, np. 90°. |
| **Radian** | Inna jednostka miary kąta, używana przez funkcje trygonometryczne Pythona. |
| **`math.radians()`** | Zamienia stopnie na radiany. |
| **`math.degrees()`** | Zamienia radiany na stopnie. |
| **`math.sin()`** | Oblicza sinus kąta podanego w radianach. |
| **`math.cos()`** | Oblicza cosinus kąta podanego w radianach. |
| **`:.4f`** | Wyświetla liczbę z czterema miejscami po kropce. |

---

## 22. Podsumowanie

Po tej lekcji umiesz korzystać z narzędzi, których nie musisz samodzielnie pisać od początku. Potrafisz zaimportować moduł `math`, obliczyć pierwiastek, skorzystać z liczby π i wykonać działania trygonometryczne.

**Najważniejsze rzeczy do zapamiętania:**

1. Wpisz `import math`, zanim skorzystasz z funkcji modułu.
2. `math.sqrt(liczba)` oblicza pierwiastek kwadratowy.
3. `math.floor()` i `math.ceil()` mają różne zasady zaokrąglania.
4. **Sinus i cosinus w Pythonie wymagają radianów.**
5. `math.radians(kat_stopnie)` przelicza stopnie na radiany.
6. `range(1, 90)` oznacza kąty od 1° **do 89° włącznie**.
7. Łącząc pętle, funkcje i moduły, potrafisz rozwiązywać rzeczywiste zadania matematyczne.

### Czy możesz przejść do następnej lekcji?

Spróbuj bez zaglądania do notatek napisać program, który wyświetli sinus i cosinus dla kątów `0°, 30°, 60°, 90°`. Jeśli wiesz, jak użyć `import math`, `range()` i `math.radians()`, jesteś gotowy na dalszą naukę.

**W kolejnej lekcji** zajmiemy się słownikami (`dict`) i krotkami (`tuple`) — sposobami przechowywania i porządkowania informacji, które przydadzą się w kolejnych programach.

---

*Materiał szkoleniowy — Python od zera, lekcja 6. Przykładowe programy znajdują się w archiwum ZIP dołączonym do lekcji.*
