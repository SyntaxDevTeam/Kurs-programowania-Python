# Python od zera — Lekcja 5

**Poziom:** nauka od podstaw  
**Temat:** funkcje, parametry i `return` — jak tworzyć własne fragmenty programu  
**Czas:** około 60–90 minut (razem z ćwiczeniami)  
**Potrzebujesz:** Pythona 3 oraz edytora, np. Thonny lub Visual Studio Code.

> **Jak pracować z lekcją?** Czytaj kolejne rozdziały, przepisuj przykłady do plików `.py` i uruchamiaj je samodzielnie. Następnie zmieniaj pojedyncze wartości i próbuj przewidywać wynik. Ćwiczenia wykonuj bez zaglądania do rozwiązań — znajdziesz je pod koniec materiału. Jeśli 10 zadań zajmie Ci więcej czasu, możesz podzielić pracę na dwa spotkania.

## Czego nauczysz się w tej lekcji?

Po zakończeniu lekcji będziesz umieć:

- wyjaśnić, po co tworzymy **funkcje** i kiedy warto ich używać;
- napisać funkcję rozpoczynającą się od słowa `def`;
- odróżnić **parametr** od **argumentu** oraz definicję od wywołania funkcji;
- rozpoznać różnicę między `print()` a `return`;
- korzystać ze **zmiennych lokalnych**, wartości domyślnych parametrów i `None`;
- sprawdzać poprawność danych oraz obsługiwać wybrane błędy za pomocą `try` i `except`;
- stworzyć przelicznik mil na kilometry i kalkulator zabezpieczony przed dzieleniem przez zero;
- samodzielnie rozwiązywać zadania łączące funkcje z warunkami, pętlami i listami.

---

## 1. Przypomnienie z poprzedniej lekcji

W lekcji 4 poznaliśmy **napisy** oraz **listy**. Potrafimy już przejść po elementach listy i policzyć ich sumę:

```python
oceny = [3, 4, 5]
suma = 0

for ocena in oceny:
    suma += ocena

print(suma)  # 12
```

Jeśli podobne obliczenie będzie potrzebne w kilku miejscach programu, nie musimy za każdym razem pisać całej pętli od początku. Możemy zamknąć ją w **funkcji**, nadać jej nazwę i uruchamiać wielokrotnie.

To właśnie temat dzisiejszej lekcji. Nie potrzebujesz żadnych dodatkowych bibliotek — moduł `math` poznamy w lekcji 6.

---

## 2. Po co są funkcje?

Wyobraź sobie program, który wita trzy osoby:

```python
print("Cześć, Ania!")
print("Miłego dnia!")

print("Cześć, Tomek!")
print("Miłego dnia!")

print("Cześć, Ola!")
print("Miłego dnia!")
```

Program działa, ale trzy razy powtarzamy te same czynności. Przy większym programie prowadzi to do długiego i trudnego w poprawianiu kodu.

**Funkcja** to fragment programu, któremu nadajemy nazwę. Możemy go później uruchamiać wielokrotnie, ilekroć będzie potrzebny.

```python
def przywitaj():
    print("Cześć!")
    print("Miłego dnia!")

przywitaj()
przywitaj()
```

Wynik:

```text
Cześć!
Miłego dnia!
Cześć!
Miłego dnia!
```

### Co oznaczają poszczególne elementy?

```python
def przywitaj():
    print("Cześć!")
```

- `def` — mówi Pythonowi: „teraz definiuję funkcję”.
- `przywitaj` — nazwa wymyślona przez nas.
- `()` — nawiasy przeznaczone m.in. na dane przekazywane funkcji. Tutaj są puste.
- `:` — rozpoczyna blok kodu.
- Wcięcie przed `print()` — wskazuje, które instrukcje należą do funkcji.

**Samo napisanie funkcji nie powoduje jej wykonania.** Wykonanie następuje dopiero po jej wywołaniu, np. `przywitaj()`.

### Sprawdź samodzielnie

Co stanie się po uruchomieniu tego programu?

```python
def powitanie():
    print("Witaj w Pythonie!")
```

**Odpowiedź:** nic nie pojawi się na ekranie. Funkcja została tylko zdefiniowana, lecz nikt jej nie wywołał.

---

## 3. Definiowanie i wywoływanie funkcji

Spójrz na ten przykład:

```python
print("Początek programu")

def pokaz_komunikat():
    print("To jest wnętrze funkcji")

print("Przed wywołaniem")
pokaz_komunikat()
print("Koniec programu")
```

Wynik:

```text
Początek programu
Przed wywołaniem
To jest wnętrze funkcji
Koniec programu
```

Python wykonuje instrukcje w kolejności. Definicję funkcji zapamiętuje, a jej wnętrze uruchamia wtedy, kiedy napotka `pokaz_komunikat()`.

### Nazwy funkcji

Dobre nazwy informują, co robi dana funkcja:

```python
def policz_sume():
    print(2 + 3)

def wyswietl_menu():
    print("1. Start")
    print("2. Koniec")
```

Stosuj małe litery i podkreślenia między wyrazami. Unikaj nazw takich jak `a`, `cos123` lub `funkcja1`, jeżeli nie wyjaśniają przeznaczenia funkcji.

### Częsty błąd: brak wcięcia

Niepoprawnie:

```python
# Ten przykład celowo zawiera błąd!
# def przywitaj():
# print("Cześć")
```

Poprawnie:

```python
def przywitaj():
    print("Cześć")
```

Wcięcie (zwykle 4 spacje) jest w Pythonie niezbędne.

---

## 4. Parametry, czyli dane przekazywane do funkcji

Funkcja, która zawsze mówi to samo, nie jest jeszcze bardzo elastyczna. A co, jeśli chcemy, aby witała dowolną osobę?

```python
def przywitaj(imie):
    print(f"Cześć, {imie}!")

przywitaj("Ania")
przywitaj("Tomek")
przywitaj("Ola")
```

Wynik:

```text
Cześć, Ania!
Cześć, Tomek!
Cześć, Ola!
```

`imie` w definicji jest **parametrem** funkcji. Tekst `"Ania"` podany przy wywołaniu jest **argumentem**.

Możesz myśleć o parametrze jak o pustym miejscu w formularzu, a o argumencie — jak o wartości wpisanej w to miejsce.

### Funkcja z dwoma parametrami

```python
def przedstaw(imie, wiek):
    print(f"Mam na imię {imie} i mam {wiek} lat.")

przedstaw("Kasia", 16)
przedstaw("Marek", 18)
```

Wynik:

```text
Mam na imię Kasia i mam 16 lat.
Mam na imię Marek i mam 18 lat.
```

Podczas zwykłego wywołania kolejność argumentów odpowiada kolejności parametrów:

- pierwszy argument trafia do `imie`,
- drugi trafia do `wiek`.

### Parametry mogą być liczbami

```python
def pokaz_sume(a, b):
    print(a + b)

pokaz_sume(4, 7)
pokaz_sume(10, 20)
```

Wynik:

```text
11
30
```

### Minićwiczenie

Utwórz funkcję `pokaz_kwadrat(liczba)`, która wypisze kwadrat otrzymanej liczby. Wywołaj ją dla `3` i `5`.

---

## 5. `return` — zwracanie wyniku

To jeden z najważniejszych tematów tej lekcji.

Do tej pory używaliśmy `print()` do pokazania wyniku na ekranie. Ale czasami chcemy **przekazać wynik innemu fragmentowi programu**, np. wykonać na nim kolejne obliczenie.

### Funkcja wyświetlająca wynik

```python
def dodaj(a, b):
    print(a + b)

dodaj(2, 3)
```

Na ekranie pojawi się `5`. Problem polega na tym, że funkcja tylko **wyświetla** wynik.

### Funkcja zwracająca wynik

```python
def dodaj(a, b):
    return a + b

wynik = dodaj(2, 3)
print(wynik)
```

Wynik:

```text
5
```

**`return` oddaje obliczoną wartość do miejsca, z którego wywołaliśmy funkcję.** Dzięki temu można użyć jej dalej.

```python
def dodaj(a, b):
    return a + b

wynik = dodaj(2, 3)
podwojony = wynik * 2

print(wynik)
print(podwojony)
```

Wynik:

```text
5
10
```

### `print()` a `return` — porównanie

| `print()` | `return` |
|---|---|
| Pokazuje coś na ekranie | Oddaje wartość wywołującemu |
| Samo wyświetlenie nie jest wynikiem funkcji | Pozwala zapisać wynik do zmiennej |
| Przydaje się do komunikatów | Przydaje się do obliczeń i pracy z danymi |
| Nie kończy funkcji | Kończy działanie funkcji w danym miejscu |

Przyjrzyj się subtelnej różnicy:

```python
def dodaj_z_print(a, b):
    print(a + b)

wynik = dodaj_z_print(2, 3)
print(wynik)
```

Wynik:

```text
5
None
```

Dlaczego `None`? Ponieważ funkcja nie użyła `return`, Python automatycznie zwrócił specjalną wartość `None`, oznaczającą brak wyniku.

### `return` kończy wykonywanie funkcji

```python
def sprawdz_wiek(wiek):
    if wiek < 18:
        return "Osoba niepełnoletnia"

    return "Osoba pełnoletnia"

print(sprawdz_wiek(15))
print(sprawdz_wiek(20))
```

Wynik:

```text
Osoba niepełnoletnia
Osoba pełnoletnia
```

Dla wieku `15` pierwsze `return` kończy działanie funkcji. Python nie wykonuje już późniejszych instrukcji tej funkcji.

### Zapamiętaj

> **`print()` służy do pokazywania danych, a `return` do przekazywania wyników.** W funkcjach obliczeniowych zazwyczaj wygodniej jest używać `return`.

---

## 6. Zmienne wewnątrz funkcji — zakres widoczności

Spójrz na przykład:

```python
def policz_pole():
    bok = 4
    return bok * bok

print(policz_pole())
```

Wynik:

```text
16
```

Zmienna `bok` została utworzona **wewnątrz funkcji**. Jest to zmienna lokalna — zwykle można korzystać z niej tylko wewnątrz tej funkcji.

```python
def policz_pole():
    bok = 4
    return bok * bok

# BŁĄD: poza funkcją zmienna 'bok' nie istnieje.
# print(bok)
```

### Każde wywołanie dostaje własne wartości parametrów

```python
def policz_pole(bok):
    wynik = bok * bok
    return wynik

print(policz_pole(3))
print(policz_pole(6))
```

Wynik:

```text
9
36
```

Nie trzeba tworzyć osobnej funkcji dla każdego rozmiaru kwadratu.

### Ta sama nazwa nie musi oznaczać tej samej zmiennej

```python
liczba = 100

def pokaz():
    liczba = 5
    print(liczba)

pokaz()
print(liczba)
```

Wynik:

```text
5
100
```

Wewnętrzna `liczba` jest zmienną lokalną, a zewnętrzna pozostała bez zmian.

**Dobra praktyka:** przekazuj funkcjom potrzebne dane w parametrach i zwracaj wynik przez `return`. Program jest wtedy łatwiejszy do zrozumienia.

---

## 7. Parametry domyślne i argumenty nazwane

Niektóre dane chcemy podawać tylko wtedy, gdy są inne niż zwykle.

```python
def przywitaj(imie, powitanie="Cześć"):
    return f"{powitanie}, {imie}!"

print(przywitaj("Ala"))
print(przywitaj("Ala", "Dzień dobry"))
```

Wynik:

```text
Cześć, Ala!
Dzień dobry, Ala!
```

`powitanie="Cześć"` oznacza: jeśli przy wywołaniu nie podamy innego powitania, użyj tekstu `"Cześć"`.

Można też podawać argumenty **po nazwie**:

```python
def przedstaw(imie, wiek):
    print(f"{imie} ma {wiek} lat.")

przedstaw(wiek=17, imie="Ola")
```

Wynik:

```text
Ola ma 17 lat.
```

Gdy używamy nazw, Python wie, do którego parametru przypisać wartość, niezależnie od kolejności.

### Praktyczny przykład: prosty rachunek

```python
def cena_po_rabacie(cena, rabat=10):
    return cena * (100 - rabat) / 100

print(cena_po_rabacie(100))
print(cena_po_rabacie(100, 20))
```

Wynik:

```text
90.0
80.0
```

Pamiętaj: w tym przykładzie zakładamy, że rabat jest podany w procentach i mieści się od `0` do `100`.

---

## 8. Jedna funkcja powinna mieć jasne zadanie

Przykład dobrego podziału:

```python
def oblicz_pole_prostokata(szerokosc, wysokosc):
    return szerokosc * wysokosc

szerokosc = float(input("Szerokość: "))
wysokosc = float(input("Wysokość: "))

pole = oblicz_pole_prostokata(szerokosc, wysokosc)
print(f"Pole prostokąta: {pole}")
```

Co robią poszczególne części?

1. Funkcja zna wzór i oblicza pole.
2. `input()` pobiera dane od użytkownika.
3. `float()` zamienia tekst na liczbę, np. `"3.5"` na `3.5`.
4. `print()` wyświetla gotowy wynik.

Dzięki takiemu podziałowi funkcję obliczającą pole można wykorzystać w innym programie bez przepisywania wzoru.

### Można używać funkcji wewnątrz innych funkcji

```python
def pole_kwadratu(bok):
    return bok * bok

def suma_pol_dwoch_kwadratow(a, b):
    return pole_kwadratu(a) + pole_kwadratu(b)

print(suma_pol_dwoch_kwadratow(2, 3))
```

Wynik:

```text
13
```

To po prostu dwie funkcje współpracujące ze sobą.

---

## 9. Kontrola poprawności danych

W praktycznym programie użytkownik może podać niewłaściwe dane.

### Problem 1: wpisanie liter zamiast liczby

```python
# Jeśli użytkownik wpisze "abc", pojawi się błąd ValueError.
# liczba = float(input("Podaj liczbę: "))
```

Możemy obsłużyć taki przypadek za pomocą `try` i `except`:

```python
try:
    liczba = float(input("Podaj liczbę: "))
    print(f"Wpisano: {liczba}")
except ValueError:
    print("Błąd: wpisz liczbę, na przykład 2 lub 2.5.")
```

`try` oznacza: „spróbuj wykonać ten kod”. Jeśli podczas zamiany tekstu na liczbę wystąpi `ValueError`, uruchomi się część `except ValueError`.

> Dla uproszczenia w przykładach podawaj liczby dziesiętne z kropką, np. `2.5`, a nie z przecinkiem `2,5`.

### Problem 2: dzielenie przez zero

W matematyce nie można dzielić przez zero. Python zgłasza wtedy błąd `ZeroDivisionError`.

```python
# Nie uruchamiaj poniższego wiersza — pokazuje błędne działanie.
# print(10 / 0)
```

Możemy sprawdzić dzielnik, zanim wykonamy działanie:

```python
def podziel(a, b):
    if b == 0:
        return None

    return a / b

wynik = podziel(10, 2)
print(wynik)
```

Wynik:

```text
5.0
```

W tym programie `None` jest umowną informacją, że nie otrzymano prawidłowego wyniku. Dla początkujących jest to prosty i czytelny sposób sygnalizowania błędnego dzielnika.

---

## 10. Projekt 1 — przelicznik mil na kilometry

**Zadanie:** napisz program, który zapyta o odległość w milach i pokaże ją w kilometrach.

### Krok 1: poznaj wzór

Jedna mila międzynarodowa ma dokładnie **1,609344 kilometra**.

Zatem:

```text
kilometry = mile × 1.609344
```

Przykład: `5 mil = 8.04672 km`.

### Krok 2: napisz funkcję

```python
def mile_na_kilometry(mile):
    return mile * 1.609344

print(mile_na_kilometry(5))
```

Wynik:

```text
8.04672
```

Co dzieje się w programie?

1. `def mile_na_kilometry(mile):` definiuje funkcję z parametrem `mile`.
2. `return mile * 1.609344` oblicza wartość i zwraca ją.
3. `mile_na_kilometry(5)` przekazuje do funkcji liczbę `5`.
4. `print()` wyświetla otrzymany wynik.

### Krok 3: pobierz dane od użytkownika

```python
def mile_na_kilometry(mile):
    return mile * 1.609344

mile = float(input("Podaj odległość w milach: "))
kilometry = mile_na_kilometry(mile)

print(f"{mile} mil to {kilometry:.2f} km.")
```

Jeśli wpiszesz `5`, zobaczysz:

```text
Podaj odległość w milach: 5
5.0 mil to 8.05 km.
```

### Co oznacza `:.2f`?

Zapis `{kilometry:.2f}` w f-stringu wyświetla liczbę z **dwoma miejscami po przecinku**. Nie zmienia wartości zapisanej w zmiennej `kilometry`; dotyczy tylko prezentacji.

### Krok 4: zabezpiecz dane

Wpisanie tekstu zamiast liczby nie powinno powodować niezrozumiałego komunikatu o błędzie. Odległość nie powinna też być ujemna.

```python
def mile_na_kilometry(mile):
    return mile * 1.609344

try:
    mile = float(input("Podaj odległość w milach: "))

    if mile < 0:
        print("Odległość nie może być ujemna.")
    else:
        kilometry = mile_na_kilometry(mile)
        print(f"{mile:g} mil = {kilometry:.2f} km")

except ValueError:
    print("Błąd: podaj poprawną liczbę, np. 3.5.")
```

Nowy zapis `{mile:g}` wyświetla liczby w zwięzłej formie — np. `5.0` jako `5`.

### Sprawdź program

| Wpisane mile | Oczekiwany wynik |
|---:|---|
| `0` | `0 mil = 0.00 km` |
| `1` | `1 mil = 1.61 km` |
| `5` | `5 mil = 8.05 km` |
| `-2` | Informacja o ujemnej odległości |
| `abc` | Informacja o błędnej liczbie |

---

## 11. Projekt 2 — bezpieczny kalkulator dzielenia

**Zadanie:** pobierz dwie liczby, oblicz iloraz i obsłuż dwie sytuacje: wpisanie liter zamiast liczby oraz próbę dzielenia przez zero.

### Krok 1: funkcja obliczeniowa

```python
def bezpieczne_dzielenie(a, b):
    if b == 0:
        return None

    return a / b
```

Funkcja zwraca:

- wynik dzielenia, jeśli `b` nie jest zerem;
- `None`, jeśli `b` jest równe zero.

### Krok 2: sprawdź wynik

```python
def bezpieczne_dzielenie(a, b):
    if b == 0:
        return None

    return a / b

wynik = bezpieczne_dzielenie(10, 0)

if wynik is None:
    print("Nie można dzielić przez zero.")
else:
    print(f"Wynik: {wynik}")
```

Wynik:

```text
Nie można dzielić przez zero.
```

### Co oznacza `is None`?

`None` to specjalna wartość oznaczająca brak wyniku. Do sprawdzania, czy coś **jest właśnie tą wartością**, w Pythonie zwykle używamy `is None`.

Ważne: **zero jest prawidłowym wynikiem dzielenia**, np. `0 / 5` to `0.0`. Dlatego nie możemy mylić `0` z `None`.

### Krok 3: dodaj pobieranie danych i obsługę błędów

```python
def bezpieczne_dzielenie(a, b):
    if b == 0:
        return None

    return a / b

print("=== Kalkulator dzielenia ===")

try:
    a = float(input("Podaj pierwszą liczbę: "))
    b = float(input("Podaj drugą liczbę: "))

    wynik = bezpieczne_dzielenie(a, b)

    if wynik is None:
        print("Błąd: nie można dzielić przez zero.")
    else:
        print(f"Wynik dzielenia: {wynik:g}")

except ValueError:
    print("Błąd: obie wartości muszą być liczbami.")
```

### Przykład 1 — poprawne dane

```text
=== Kalkulator dzielenia ===
Podaj pierwszą liczbę: 10
Podaj drugą liczbę: 2
Wynik dzielenia: 5
```

### Przykład 2 — dzielenie przez zero

```text
=== Kalkulator dzielenia ===
Podaj pierwszą liczbę: 10
Podaj drugą liczbę: 0
Błąd: nie można dzielić przez zero.
```

### Przykład 3 — wpisano tekst

```text
=== Kalkulator dzielenia ===
Podaj pierwszą liczbę: jabłko
Błąd: obie wartości muszą być liczbami.
```

### Sprawdź również przypadki graniczne

| Liczby | Oczekiwany wynik |
|---|---|
| `10` i `2` | `5` |
| `0` i `5` | `0` |
| `5` i `2` | `2.5` |
| `-9` i `3` | `-3` |
| `10` i `0` | Komunikat o dzieleniu przez zero |
| `abc` i `4` | Komunikat o nieprawidłowej liczbie |

---

## 12. Połączenie funkcji z listami i pętlami

Z poprzedniej lekcji znasz listy, np. `[4, 5, 3]`.

Spróbujmy obliczyć średnią z listy ocen:

```python
def oblicz_srednia(oceny):
    if len(oceny) == 0:
        return None

    suma = 0

    for ocena in oceny:
        suma += ocena

    return suma / len(oceny)

oceny = [4, 5, 3, 4]
wynik = oblicz_srednia(oceny)
print(f"Średnia: {wynik:.2f}")
```

Wynik:

```text
Średnia: 4.00
```

Zwróć uwagę na trzy rzeczy:

1. Funkcja otrzymuje całą listę w parametrze `oceny`.
2. Pętla dodaje kolejne oceny.
3. `return` zwraca średnią, którą potem wyświetlamy.

Sprawdzenie `len(oceny) == 0` chroni przed próbą podzielenia sumy przez zero, gdy lista jest pusta.

### Rozszerzenie

Co się stanie po zmianie `oceny = [4, 5, 3, 4]` na `oceny = []`? Funkcja zwróci `None`. Aby nie formatować wartości `None` jako liczby, można sprawdzić ją przed wyświetleniem:

```python
oceny = []
wynik = oblicz_srednia(oceny)

if wynik is None:
    print("Nie ma ocen do obliczenia średniej.")
else:
    print(f"Średnia: {wynik:.2f}")
```

---

## 13. Typowe błędy początkujących

### Błąd A — funkcja nie została wywołana

```python
def wyswietl_napis():
    print("Witaj!")

# Brakuje: wyswietl_napis()
```

Funkcję trzeba wywołać przez zapis z nawiasami: `wyswietl_napis()`.

### Błąd B — `print()` zamiast `return`

```python
def oblicz(a, b):
    print(a + b)

wynik = oblicz(2, 4)  # pokaże 6, ale do wynik trafi None
```

Jeśli później potrzebujesz wyniku w obliczeniach, zwróć go przez `return`.

### Błąd C — kod po `return`

```python
def test():
    return 5
    # print("Tego nie zobaczysz")
```

Po wykonaniu `return` funkcja kończy działanie.

### Błąd D — nieprawidłowa liczba argumentów

```python
def suma(a, b):
    return a + b

# Błąd: podano tylko jeden z dwóch wymaganych argumentów.
# suma(5)
```

Musisz przekazać oba argumenty, np. `suma(5, 3)`.

### Błąd E — mylenie `=` i `==`

```python
def sprawdz_zero(liczba):
    if liczba == 0:
        return True

    return False
```

`=` przypisuje wartość, a `==` porównuje dwie wartości.

### Błąd F — używanie zmiennej lokalnej poza funkcją

```python
def licz():
    suma = 2 + 3
    return suma

wynik = licz()
print(wynik)  # Poprawnie
# print(suma)  # Błąd: nie ma tutaj zmiennej suma
```

### Błąd G — porównywanie wyniku `input()` bez konwersji

```python
# input() zwraca tekst.
# Dlatego trzeba użyć np. float() lub int().
liczba = float(input("Podaj liczbę: "))
```

### Błąd H — literówka w nazwie funkcji

```python
def policz_pole(bok):
    return bok * bok

print(policz_pole(4))  # Nazwa musi być identyczna.
```

---

## 14. Dobre nawyki od początku

Przy pisaniu funkcji zwracaj uwagę na kilka prostych zasad:

- **Jedna funkcja — jedno jasne zadanie.** Np. `mile_na_kilometry()` przelicza jednostki, a nie wyświetla całe menu programu.
- **Czytelna nazwa.** `oblicz_srednia()` mówi więcej niż `os()`.
- **Niewielka liczba parametrów.** Każdy parametr powinien być potrzebny.
- **Zwracanie wyniku.** Obliczenia zwykle zapisuj w funkcjach z `return`.
- **Sprawdzanie danych.** Nie zakładaj, że użytkownik zawsze wpisze poprawną wartość.
- **Testowanie granic.** Sprawdź `0`, liczby ujemne, pustą listę oraz nietypowe dane.

### Miniściąga

```python
# Funkcja bez parametrów:
def powiedz_czesc():
    print("Cześć")

# Funkcja z parametrem i zwracaną wartością:
def podwoj(liczba):
    return liczba * 2

# Funkcja z parametrem domyślnym:
def powitaj(imie="Gościu"):
    return f"Witaj, {imie}!"

# Wywołania:
powiedz_czesc()
print(podwoj(7))
print(powitaj())
print(powitaj("Ola"))
```

---

## 15. Sprawdź, czy rozumiesz najważniejsze pojęcia

Upewnij się, że potrafisz odpowiedzieć własnymi słowami:

1. Co oznacza `def`?
2. Czym różni się definicja funkcji od jej wywołania?
3. Co jest parametrem, a co argumentem?
4. Jaka jest różnica między `print()` a `return`?
5. Co zwraca funkcja bez `return`?
6. Dlaczego warto oddzielać obliczenia od pobierania danych?
7. Jak uniknąć dzielenia przez zero?
8. Co oznacza zmienna lokalna?

Jeżeli na któreś pytanie trudno odpowiedzieć, wróć do odpowiedniego rozdziału.

---

## 16. Zadania do samodzielnego wykonania

**Zasada:** najpierw rozwiąż je bez zaglądania do rozdziału 17. Każde zadanie można wykonać za pomocą poznanych dotychczas konstrukcji.

### Zadanie 1 — Powitanie (łatwe)

**Treść:** napisz funkcję `powitaj(imie)`, która zwraca tekst `Witaj, [imię]!`. Następnie pobierz imię od użytkownika i wyświetl wynik wywołania funkcji.

**Przykład:** dla `Ala` program ma wyświetlić `Witaj, Ala!`.

**Podpowiedź:** użyj `return` i f-stringu.

### Zadanie 2 — Kwadrat i sześcian (łatwe)

**Treść:** napisz dwie funkcje: `kwadrat(liczba)` oraz `szescian(liczba)`. Każda ma zwracać odpowiedni wynik działania. Wyświetl wyniki dla liczby podanej przez użytkownika.

**Przykład:** dla `3`: kwadrat to `9`, sześcian to `27`.

**Podpowiedź:** sześcian liczby to liczba pomnożona przez siebie trzy razy.

### Zadanie 3 — Czy liczba jest parzysta? (łatwe)

**Treść:** napisz funkcję `czy_parzysta(liczba)`, która zwraca `True` dla liczby parzystej i `False` dla nieparzystej. Użytkownik podaje liczbę całkowitą, a program wyświetla odpowiedni komunikat.

**Przykład:** `8` → `Liczba jest parzysta.`; `9` → `Liczba jest nieparzysta.`

**Podpowiedź:** przypomnij sobie operator `%`.

### Zadanie 4 — Cena po rabacie (średnie)

**Treść:** napisz funkcję `cena_po_rabacie(cena, rabat=10)`. Ma ona zwracać cenę pomniejszoną o określony procent. Wywołaj funkcję dla ceny `200` z rabatem domyślnym, a następnie z rabatem `25`.

**Oczekiwane wyniki:** `180.00` i `150.00`.

**Podpowiedź:** rabat `10%` oznacza, że płacimy `90%` ceny.

### Zadanie 5 — Średnia z ocen (średnie)

**Treść:** napisz funkcję `srednia(oceny)` przyjmującą listę ocen. Jeśli lista jest pusta, funkcja ma zwrócić `None`. W przeciwnym razie ma zwrócić średnią arytmetyczną.

**Przykład:** `[3, 4, 5]` → `4.0`; `[]` → `None`.

**Podpowiedź:** użyj pętli `for`, `len()` i `return`.

### Zadanie 6 — Przelicznik mil (średnie)

**Treść:** napisz funkcję `mile_na_km(mile)`. Pobierz od użytkownika liczbę mil, sprawdź, czy jest nieujemna, i wyświetl wynik z dokładnością do dwóch miejsc po przecinku. W przypadku wpisania tekstu zamiast liczby wyświetl komunikat o błędzie.

**Przykład:** `10` mil → `16.09 km`.

**Podpowiedź:** skorzystaj z `float()`, `try`, `except ValueError` i mnożnika `1.609344`.

### Zadanie 7 — Bezpieczne dzielenie (średnie)

**Treść:** napisz funkcję `podziel(a, b)`, która zwraca `None`, gdy `b` wynosi zero, a w innych przypadkach wynik dzielenia. Pobierz dwie liczby od użytkownika. Zabezpiecz program przed błędnym tekstem i dzieleniem przez zero.

**Przykład:** `12` i `4` → `3`; `12` i `0` → `Nie można dzielić przez zero.`

**Podpowiedź:** po wywołaniu funkcji sprawdź `wynik is None`.

### Zadanie 8 — Kasa biletowa (trudniejsze)

**Treść:** w kinie bilet normalny kosztuje `25 zł`, a ulgowy `18 zł`. Napisz funkcję `koszt_biletow(normalne, ulgowe)`, która zwraca łączną kwotę. Program ma pobrać od użytkownika obie liczby biletów (całkowite, nieujemne), a następnie wyświetlić koszt. Błędne dane należy obsłużyć czytelnym komunikatem.

**Przykład:** `2` normalne i `3` ulgowe → `104.00 zł`.

**Podpowiedź:** wykorzystaj `int()`, `try`, `except ValueError` i funkcję z dwoma parametrami.

### Zadanie 9 — Zgadnij hasło (trudniejsze)

**Treść:** napisz funkcję `poprawne_haslo(podane, oczekiwane)`, zwracającą `True` lub `False`. Program ma pozwalać użytkownikowi wpisywać hasło maksymalnie **3 razy**. Po poprawnym wpisaniu wypisuje `Dostęp przyznany.` i kończy próby. Gdy trzy próby są błędne, wypisuje `Dostęp zablokowany.`

**Przykład:** oczekiwane hasło to `python123`; druga poprawna próba daje dostęp.

**Podpowiedź:** połącz `for`, `range()`, `break` i funkcję zwracającą wartość logiczną.

### Zadanie 10 — Zamiana stopni Celsjusza (trudniejsze)

**Treść:** napisz funkcję `celsjusz_na_fahrenheit(celsjusz)`, która zwraca temperaturę w stopniach Fahrenheita. Następnie pobierz temperaturę, wywołaj funkcję i pokaż wynik. Obsłuż niepoprawny tekst.

**Wzór:** `F = C * 9 / 5 + 32`.

**Przykłady:** `0°C` → `32.0°F`; `100°C` → `212.0°F`.

**Podpowiedź:** najpierw napisz funkcję obliczeniową, później dopisz obsługę użytkownika.

---

## 17. Rozwiązania zadań — zajrzyj po samodzielnej próbie

**Uwaga:** rozwiązania poniżej to tylko jedne z wielu poprawnych możliwości.

### Rozwiązanie 1 — Powitanie

```python
def powitaj(imie):
    return f"Witaj, {imie}!"

imie = input("Podaj imię: ")
print(powitaj(imie))
```

Funkcja otrzymuje tekst `imie`, buduje komunikat i przekazuje go za pomocą `return`. Program dopiero później pokazuje komunikat przez `print()`.

### Rozwiązanie 2 — Kwadrat i sześcian

```python
def kwadrat(liczba):
    return liczba * liczba

def szescian(liczba):
    return liczba * liczba * liczba

liczba = int(input("Podaj liczbę: "))
print(f"Kwadrat: {kwadrat(liczba)}")
print(f"Sześcian: {szescian(liczba)}")
```

Każda funkcja otrzymuje ten sam argument, ale wykonuje inne obliczenie.

### Rozwiązanie 3 — Parzystość

```python
def czy_parzysta(liczba):
    return liczba % 2 == 0

liczba = int(input("Podaj liczbę całkowitą: "))

if czy_parzysta(liczba):
    print("Liczba jest parzysta.")
else:
    print("Liczba jest nieparzysta.")
```

Operator `%` daje resztę z dzielenia. Dla liczby parzystej reszta z dzielenia przez `2` wynosi `0`.

### Rozwiązanie 4 — Rabat

```python
def cena_po_rabacie(cena, rabat=10):
    return cena * (100 - rabat) / 100

print(f"Cena po rabacie 10%: {cena_po_rabacie(200):.2f} zł")
print(f"Cena po rabacie 25%: {cena_po_rabacie(200, 25):.2f} zł")
```

W pierwszym wywołaniu pomijamy drugi argument. Python wykorzystuje wtedy `rabat=10` z definicji funkcji.

### Rozwiązanie 5 — Średnia

```python
def srednia(oceny):
    if len(oceny) == 0:
        return None

    suma = 0
    for ocena in oceny:
        suma += ocena

    return suma / len(oceny)

oceny = [3, 4, 5]
wynik = srednia(oceny)

if wynik is None:
    print("Nie podano ocen.")
else:
    print(f"Średnia: {wynik:.2f}")
```

Gdy lista jest pusta, funkcja kończy się przed dzieleniem. W przeciwnym razie pętla dodaje oceny i oblicza średnią.

### Rozwiązanie 6 — Mile na kilometry

```python
def mile_na_km(mile):
    return mile * 1.609344

try:
    mile = float(input("Podaj odległość w milach: "))

    if mile < 0:
        print("Odległość nie może być ujemna.")
    else:
        print(f"{mile_na_km(mile):.2f} km")

except ValueError:
    print("Wpisz poprawną liczbę.")
```

`try` i `except` obsługują sytuację, gdy `float()` nie potrafi zamienić tekstu na liczbę. Osobny `if` pilnuje, aby odległość nie była ujemna.

### Rozwiązanie 7 — Bezpieczne dzielenie

```python
def podziel(a, b):
    if b == 0:
        return None

    return a / b

try:
    a = float(input("Pierwsza liczba: "))
    b = float(input("Druga liczba: "))

    wynik = podziel(a, b)

    if wynik is None:
        print("Nie można dzielić przez zero.")
    else:
        print(f"Wynik: {wynik:g}")

except ValueError:
    print("Podaj dwie poprawne liczby.")
```

Program rozdziela obliczanie wyniku od obsługi użytkownika. Funkcja `podziel()` nie musi wiedzieć, skąd pochodzą liczby.

### Rozwiązanie 8 — Kasa biletowa

```python
def koszt_biletow(normalne, ulgowe):
    return normalne * 25 + ulgowe * 18

try:
    normalne = int(input("Liczba biletów normalnych: "))
    ulgowe = int(input("Liczba biletów ulgowych: "))

    if normalne < 0 or ulgowe < 0:
        print("Liczba biletów nie może być ujemna.")
    else:
        koszt = koszt_biletow(normalne, ulgowe)
        print(f"Do zapłaty: {koszt:.2f} zł")

except ValueError:
    print("Podaj poprawne, całkowite liczby biletów.")
```

Najpierw `int()` sprawdza, czy da się odczytać liczby całkowite. Następnie `if` sprawdza, czy nie są ujemne. Funkcja oblicza koszt tylko dla prawidłowych danych.

### Rozwiązanie 9 — Zgadnij hasło

```python
def poprawne_haslo(podane, oczekiwane):
    return podane == oczekiwane

haslo = "python123"
zalogowano = False

for proba in range(3):
    podane = input("Podaj hasło: ")

    if poprawne_haslo(podane, haslo):
        zalogowano = True
        print("Dostęp przyznany.")
        break
    else:
        print("Niepoprawne hasło.")

if not zalogowano:
    print("Dostęp zablokowany.")
```

Funkcja porównuje dwa napisy. Pętla dopuszcza trzy próby. `break` przerywa ją natychmiast po poprawnym haśle. Zmienna `zalogowano` pozwala po pętli ustalić, czy zakończyła się sukcesem.

> To zadanie służy tylko do ćwiczenia funkcji i pętli. W prawdziwych aplikacjach nie należy przechowywać haseł użytkowników wprost w kodzie.

### Rozwiązanie 10 — Celsjusz na Fahrenheit

```python
def celsjusz_na_fahrenheit(celsjusz):
    return celsjusz * 9 / 5 + 32

try:
    celsjusz = float(input("Temperatura w °C: "))
    fahrenheit = celsjusz_na_fahrenheit(celsjusz)
    print(f"Temperatura: {fahrenheit:.1f} °F")

except ValueError:
    print("Podaj poprawną temperaturę.")
```

Funkcja zajmuje się wyłącznie wzorem. Pozostała część programu pobiera dane i wyświetla wynik.

---

## 18. Co wyświetli ten program? — sprawdź rozumienie

**Nie uruchamiaj kodu od razu.** Najpierw zapisz swoją odpowiedź na kartce.

### Pytanie 1

```python
def dodaj(a, b):
    return a + b

print(dodaj(4, 6))
```

### Pytanie 2

```python
def pokaz(liczba):
    print(liczba * 3)

wynik = pokaz(2)
print(wynik)
```

### Pytanie 3

```python
def czy_parzysta(liczba):
    return liczba % 2 == 0

print(czy_parzysta(7))
```

### Pytanie 4

```python
def policz(a, b=2):
    return a * b

print(policz(5))
print(policz(5, 3))
```

### Pytanie 5

```python
def test():
    return "A"
    # Kod poniżej nie zostanie wykonany.
    print("B")

print(test())
```

### Pytanie 6

```python
def pierwsza_litera(napis):
    return napis[0]

print(pierwsza_litera("Python"))
```

Odpowiedzi znajdziesz w rozdziale 19.

---

## 19. Odpowiedzi: „Co wyświetli ten program?”

**Pytanie 1:** `10` — funkcja zwraca sumę `4 + 6`.

**Pytanie 2:** najpierw `6`, a w następnym wierszu `None` — funkcja wyświetla liczbę, ale niczego nie zwraca przez `return`.

**Pytanie 3:** `False` — liczba `7` jest nieparzysta.

**Pytanie 4:** najpierw `10`, później `15` — domyślna wartość `b` to `2`, a drugie wywołanie podaje `b=3`.

**Pytanie 5:** `A` — `return` kończy działanie funkcji; późniejszy kod nie wykona się.

**Pytanie 6:** `P` — znak o indeksie `0` to pierwsza litera napisu `Python`.

---

## 20. Słowniczek najważniejszych pojęć

| Termin | Znaczenie |
|---|---|
| Funkcja | Nazwany fragment kodu, który można wywoływać |
| `def` | Słowo rozpoczynające definicję funkcji |
| Wywołanie | Uruchomienie funkcji, np. `powitaj()` |
| Parametr | Nazwa danych przyjmowanych przez funkcję |
| Argument | Wartość przekazana do funkcji podczas wywołania |
| `return` | Zwrócenie wyniku i zakończenie działania funkcji |
| `None` | Specjalna wartość oznaczająca brak wartości/wyniku |
| Zmienna lokalna | Zmienna utworzona wewnątrz funkcji |
| Parametr domyślny | Parametr z wartością używaną, gdy nie podano argumentu |
| `try` / `except` | Próba wykonania kodu i obsługa wybranego rodzaju błędu |
| `ValueError` | Błąd nieodpowiedniej wartości, np. tekstu zamiast liczby w `int()` |

---

## 21. Podsumowanie

Po tej lekcji potrafisz:

- napisać funkcję za pomocą `def`;
- przekazać do niej dane przez parametry;
- odróżnić definicję od wywołania;
- używać `return` do przekazania wyniku;
- rozumieć znaczenie `None` i zmiennych lokalnych;
- korzystać z wartości domyślnych parametrów;
- rozdzielić obliczenia od `input()` i `print()`;
- wykryć niepoprawną liczbę i uniknąć dzielenia przez zero;
- połączyć funkcje z listami i pętlami.

### Co dalej?

**Lekcja 6 — Moduły i biblioteka `math`.** Poznamy `import`, liczbę π, pierwiastki, potęgi oraz zamianę stopni na radiany. Głównym projektem będzie program wyświetlający **sinus i cosinus kątów od 1° do 89°**, z objaśnieniem każdego kroku.

---

**Koniec lekcji 5.** Jeśli jakieś zadanie jest trudne, wróć do przykładu z tego samego rozdziału, a potem ponownie spróbuj wykonać je samodzielnie.
