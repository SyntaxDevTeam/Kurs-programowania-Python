# Python od zera — Egzamin końcowy, poziom I — odpowiedzi i rozwiązania

**Poziom:** podstawowy — podsumowanie lekcji 1–10  
**Temat:** klucz odpowiedzi, wzorcowe programy i kryteria oceniania  
**Czas:** materiał do sprawdzenia egzaminu po samodzielnym rozwiązaniu  
**Potrzebujesz:** Pythona 3 oraz edytora, np. Thonny lub Visual Studio Code.

> **Materiał dla sprawdzającego / do samokontroli.** Otwórz go dopiero po samodzielnym rozwiązaniu arkusza. Pokazany kod to **jedna z możliwych** prawidłowych wersji; inne rozwiązania spełniające wymagania zasługują na punkty.

## Jak oceniać egzamin?

Przyznajemy maksymalnie 100 punktów: 20 za teorię, 50 za dziesięć zadań oraz 30 za projekt. W zadaniach praktycznych oceniamy rezultat i sposób rozwiązania, a nie identyczność z przykładowym kodem. Każde zadanie zawiera rozpiskę punktową.

## Część A — klucz odpowiedzi (20 punktów)

| Numer | Odpowiedź | Dlaczego? |
|---:|:---:|---|
| 1 | **A** | `print()` wyświetla przekazany tekst, bez dodatkowych cudzysłowów. |
| 2 | **C** | `input()` zwraca tekst (`str`), nawet jeżeli wpisano cyfry. |
| 3 | **B** | Liter nie da się bezpośrednio zamienić na liczbę całkowitą, więc powstaje `ValueError`. |
| 4 | **D** | Warunek `7 >= 10` jest fałszywy, więc wykona się blok `else`. |
| 5 | **A** | Operator `and` wymaga spełnienia obu warunków. |
| 6 | **B** | Operator `%` zwraca resztę z dzielenia; `7 = 2 * 3 + 1`. |
| 7 | **C** | Górna granica `range()` nie należy do zakresu. |
| 8 | **D** | `while` sprawdza warunek przed każdym kolejnym wykonaniem bloku. |
| 9 | **A** | `break` natychmiast przerywa wykonywanie najbliższej otaczającej pętli. |
| 10 | **B** | Indeksy napisów zaczynają się od zera: 0 to `k`, 1 to `o`. |
| 11 | **C** | Lista ma trzy elementy, a `len()` zwraca ich liczbę. |
| 12 | **D** | Metoda `append()` dopisuje jeden element na końcu listy. |
| 13 | **A** | `get()` bez podanej wartości domyślnej zwraca `None` przy brakującym kluczu. |
| 14 | **B** | Krotka (`tuple`) jest niemodyfikowalna; próba zmiany jej elementu zgłasza `TypeError`. |
| 15 | **C** | `return` przekazuje wynik funkcji, który można przypisać do zmiennej lub wykorzystać w obliczeniu. |
| 16 | **D** | Pierwiastek kwadratowy z 81 wynosi 9; `math.sqrt()` zwraca liczbę `float`. |
| 17 | **A** | `radians()` zamienia 30 stopni na radiany, a sinus 30 stopni wynosi 0,5. |
| 18 | **B** | Tryb `a` dopisuje nowe dane na końcu pliku, tworząc go, jeśli nie istnieje. |
| 19 | **C** | `DictReader` przedstawia wiersze jako słowniki, np. `{ "cena": "4.50" }`. |
| 20 | **D** | `json.dump()` zapisuje dane w formacie JSON do wskazanego pliku. |

**Punktacja:** 1 pkt za każdą prawidłową odpowiedź, 0 pkt za błędną lub brak odpowiedzi. Razem 20 pkt.

## Część B — przykładowe rozwiązania (50 punktów)

### Zadanie 1 — Ile lat za rok? (5 pkt)

**Przykładowy kod (`Z01_powitanie.py`):**

```python
# Zadanie 1 — Powitanie i wiek za rok
imie = input('Podaj imię: ')
wiek = int(input('Podaj wiek: '))
print(f'{imie}, za rok będziesz mieć {wiek + 1} lat.')
```

**Dlaczego to działa?** Wiek to liczba, więc przed dodaniem 1 trzeba zamienić tekst z `input()` na `int`. Samo `print()` niczego nie oblicza.

**Punktacja:**

- 1 pkt — odczyt imienia przez `input()`.
- 1 pkt — odczyt wieku i zamiana przez `int()`.
- 1 pkt — prawidłowe dodanie 1 do wieku.
- 2 pkt — poprawny komunikat z imieniem i wyliczonym wiekiem.

### Zadanie 2 — Rabat w sklepie (5 pkt)

**Przykładowy kod (`Z02_rabat.py`):**

```python
# Zadanie 2 — Rabat 10% od kwoty 100 zł
kwota = float(input('Podaj kwotę zakupów: '))
if kwota < 0:
    print('Kwota nie może być ujemna.')
elif kwota >= 100:
    do_zaplaty = kwota * 0.90
    print(f'Do zapłaty: {do_zaplaty:.2f} zł')
else:
    print(f'Do zapłaty: {kwota:.2f} zł')
```

**Dlaczego to działa?** Najważniejsza jest granica: kwota `100` już uprawnia do rabatu. Ujemna kwota jest obsługiwana przed wyliczeniem zniżki.

**Punktacja:**

- 1 pkt — pobranie kwoty jako liczby.
- 1 pkt — odrzucenie kwoty ujemnej.
- 1 pkt — prawidłowy próg `>= 100`.
- 1 pkt — rabat 10%, czyli pomnożenie przez `0.90`.
- 1 pkt — wynik z dwoma miejscami po przecinku.

### Zadanie 3 — Suma liczb parzystych (5 pkt)

**Przykładowy kod (`Z03_suma_parzystych.py`):**

```python
# Zadanie 3 — Suma liczb parzystych od 1 do n
n = int(input('Podaj n: '))
suma = 0
for liczba in range(1, n + 1):
    if liczba % 2 == 0:
        suma += liczba
print(f'Suma liczb parzystych: {suma}')
```

**Dlaczego to działa?** Używamy `n + 1` w `range()`, bo górna granica nie jest włączana. Reszta z dzielenia przez 2 równa 0 oznacza liczbę parzystą.

**Punktacja:**

- 1 pkt — pobranie liczby `n`.
- 1 pkt — poprawna pętla `range(1, n + 1)`.
- 1 pkt — sprawdzenie parzystości przez `% 2 == 0`.
- 1 pkt — sumowanie do zmiennej.
- 1 pkt — wyświetlenie wyniku.

### Zadanie 4 — Licznik samogłosek (5 pkt)

**Przykładowy kod (`Z04_samogloski.py`):**

```python
# Zadanie 4 — Liczenie samogłosek łacińskich
tekst = input('Podaj tekst: ').lower()
licznik = 0
for znak in tekst:
    if znak in 'aeiouy':
        licznik += 1
print(f'Liczba samogłosek: {licznik}')
```

**Dlaczego to działa?** Metoda `.lower()` upraszcza porównania: `A` staje się `a`. Program nie liczy `ą`, `ę` ani `ó`, bo w zadaniu wskazano tylko zestaw `aeiouy`.

**Punktacja:**

- 1 pkt — pobranie napisu.
- 1 pkt — ignorowanie wielkości liter.
- 1 pkt — przejście pętlą po znakach.
- 1 pkt — sprawdzenie przynależności do `aeiouy`.
- 1 pkt — poprawny licznik i wynik.

### Zadanie 5 — Oceny w liście (5 pkt)

**Przykładowy kod (`Z05_oceny_lista.py`):**

```python
# Zadanie 5 — Podsumowanie ocen w liście
oceny = [5, 3, 4, 2, 5]
srednia = sum(oceny) / len(oceny)
najwyzsza = max(oceny)
print(f'Średnia: {srednia:.2f}')
print(f'Najwyższa ocena: {najwyzsza}')
```

**Dlaczego to działa?** Średnia wynosi `(5+3+4+2+5)/5 = 3.8`; najwyższą oceną jest `5`. Wbudowane `sum()`, `len()` i `max()` nie wymagają dodatkowego modułu.

**Punktacja:**

- 1 pkt — poprawna lista ocen.
- 1 pkt — obliczenie sumy ocen.
- 1 pkt — podzielenie przez liczbę ocen.
- 1 pkt — znalezienie oceny maksymalnej.
- 1 pkt — format wyniku zgodny z poleceniem.

### Zadanie 6 — Szukanie ceny w słowniku (5 pkt)

**Przykładowy kod (`Z06_cennik.py`):**

```python
# Zadanie 6 — Wyszukiwanie w słowniku
ceny = {'chleb': 5.50, 'mleko': 4.20, 'jajka': 10.00}
produkt = input('Podaj produkt: ').strip().lower()
cena = ceny.get(produkt)
if cena is None:
    print('Brak produktu w cenniku.')
else:
    print(f'Cena: {cena:.2f} zł')
```

**Dlaczego to działa?** Metoda `get()` zwraca `None`, gdy nie ma klucza. Dzięki temu brak produktu nie kończy programu błędem `KeyError`.

**Punktacja:**

- 1 pkt — utworzenie słownika z właściwymi cenami.
- 1 pkt — pobranie i normalizacja wpisu (`strip`, `lower`).
- 1 pkt — wyszukanie ceny.
- 1 pkt — obsługa braku produktu.
- 1 pkt — wynik z dwoma miejscami po przecinku.

### Zadanie 7 — Sinus i cosinus (5 pkt)

**Przykładowy kod (`Z07_sinus_cosinus.py`):**

```python
# Zadanie 7 — Sinus i cosinus kąta w stopniach
import math
kat = float(input('Podaj kąt w stopniach: '))
radiany = math.radians(kat)
print(f'Sinus: {math.sin(radiany):.4f}')
print(f'Cosinus: {math.cos(radiany):.4f}')
```

**Dlaczego to działa?** Funkcje `math.sin()` i `math.cos()` oczekują radianów, dlatego wywołanie `math.radians()` jest konieczne przy kącie podanym w stopniach.

**Punktacja:**

- 1 pkt — import modułu `math`.
- 1 pkt — wczytanie kąta.
- 1 pkt — konwersja przez `math.radians()`.
- 1 pkt — obliczenie sinusa i cosinusa.
- 1 pkt — cztery miejsca po przecinku.

### Zadanie 8 — Własna funkcja: mile na kilometry (5 pkt)

**Przykładowy kod (`Z08_mile_kilometry.py`):**

```python
# Zadanie 8 — Funkcja przeliczająca mile na kilometry
def mile_na_km(mile):
    return mile * 1.609344

mile = float(input('Podaj liczbę mil: '))
kilometry = mile_na_km(mile)
print(f'Kilometry: {kilometry:.2f} km')
```

**Dlaczego to działa?** `return` przekazuje liczbę z funkcji do dalszego wykorzystania. Dla 5 mil otrzymujemy `8.04672`, więc po zaokrągleniu do dwóch miejsc `8.05 km`.

**Punktacja:**

- 1 pkt — definicja funkcji przez `def`.
- 1 pkt — parametr `mile`.
- 1 pkt — poprawny przelicznik `1.609344`.
- 1 pkt — `return` i wykorzystanie wyniku funkcji.
- 1 pkt — poprawny odczyt i format wyniku.

### Zadanie 9 — Notatnik tekstowy (5 pkt)

**Przykładowy kod (`Z09_notatki.py`):**

```python
# Zadanie 9 — Dopisywanie notatek do pliku
notatka = input('Wpisz notatkę: ')
with open('notatki.txt', 'a', encoding='utf-8') as plik:
    plik.write(notatka + '\n')

with open('notatki.txt', 'r', encoding='utf-8') as plik:
    zawartosc = plik.read()

print('Zawartość pliku:')
print(zawartosc, end='')
```

**Dlaczego to działa?** Tryb `a` zachowuje wcześniejsze notatki. `\n` zapisuje nową linię, a `with` zamyka plik po zakończeniu pracy.

**Punktacja:**

- 1 pkt — odczyt notatki.
- 1 pkt — użycie trybu dopisywania `a`.
- 1 pkt — nowa linia po każdej notatce.
- 1 pkt — odczyt całego pliku.
- 1 pkt — `with` oraz UTF-8 do obu operacji.

### Zadanie 10 — Suma cen z CSV (5 pkt)

**Przykładowy kod (`Z10_suma_csv.py`):**

```python
# Zadanie 10 — Sumowanie cen z pliku CSV
import csv

try:
    with open('produkty.csv', 'r', encoding='utf-8', newline='') as plik:
        wiersze = csv.DictReader(plik)
        suma = 0.0
        for wiersz in wiersze:
            suma += float(wiersz['cena'])
    print(f'Suma cen: {suma:.2f} zł')
except FileNotFoundError:
    print('Nie znaleziono pliku produkty.csv.')
```

**Dlaczego to działa?** W CSV wszystkie wartości są początkowo tekstem, dlatego wywołujemy `float()` przed sumowaniem. Dla podanych danych suma wynosi `4.50 + 3.00 + 2.50 = 10.00`.

**Punktacja:**

- 1 pkt — poprawny odczyt pliku CSV.
- 1 pkt — użycie `csv.DictReader`.
- 1 pkt — konwersja wartości `cena` na liczby.
- 1 pkt — obliczenie i sformatowanie sumy `10.00 zł`.
- 1 pkt — przechwycenie `FileNotFoundError`.

---

## Część C — wzorcowy projekt (30 punktów)

### Dziennik ocen w JSON

**Założenia:** oceny przechowywane są w słowniku, np. `{ "Ola": [5, 4, 3] }`. Funkcje odpowiadają za pojedyncze czynności: wczytanie danych, zapis, dodanie oceny, pokazanie ocen, wyliczenie średniej, pokazanie wszystkich, usunięcie ucznia i obsługę menu.

**Kompletny program — `Projekt_dziennik_ocen.py`:**

```python
"""Projekt egzaminacyjny poziomu I — dziennik ocen w JSON."""
import json

NAZWA_PLIKU = 'oceny.json'


def wczytaj_dane():
    """Zwraca słownik lub None, jeśli plik jest uszkodzony."""
    try:
        with open(NAZWA_PLIKU, 'r', encoding='utf-8') as plik:
            dane = json.load(plik)
    except FileNotFoundError:
        return {}
    except (json.JSONDecodeError, UnicodeDecodeError, OSError):
        print('Nie można bezpiecznie odczytać danych. Plik pozostanie bez zmian.')
        return None

    # Sprawdzenie struktury chroni przed nadpisaniem niepoprawnych danych.
    if type(dane) is not dict:
        print('Nieprawidłowy format danych. Plik pozostanie bez zmian.')
        return None
    for uczen, oceny in dane.items():
        if type(uczen) is not str or not uczen.strip() or type(oceny) is not list:
            print('Nieprawidłowe dane ucznia. Plik pozostanie bez zmian.')
            return None
        for ocena in oceny:
            if type(ocena) is not int or ocena < 1 or ocena > 6:
                print('Nieprawidłowa ocena w pliku. Plik pozostanie bez zmian.')
                return None
    return dane


def zapisz_dane(dane):
    try:
        with open(NAZWA_PLIKU, 'w', encoding='utf-8') as plik:
            json.dump(dane, plik, ensure_ascii=False, indent=2)
        return True
    except OSError:
        print('Błąd zapisu danych na dysku.')
        return False


def dodaj_ocene(dane):
    uczen = input('Imię ucznia: ').strip()
    if not uczen:
        print('Imię nie może być puste.')
        return
    try:
        ocena = int(input('Ocena (1-6): '))
    except ValueError:
        print('Ocena musi być liczbą całkowitą.')
        return
    if ocena < 1 or ocena > 6:
        print('Ocena musi mieścić się w przedziale od 1 do 6.')
        return

    if uczen not in dane:
        dane[uczen] = []
    dane[uczen].append(ocena)
    if zapisz_dane(dane):
        print('Ocena została zapisana.')


def pokaz_oceny(dane):
    uczen = input('Imię ucznia: ').strip()
    if uczen not in dane:
        print('Nie znaleziono ucznia.')
    elif not dane[uczen]:
        print('Uczeń nie ma ocen.')
    else:
        print(f'Oceny ucznia {uczen}: {dane[uczen]}')


def policz_srednia(dane):
    uczen = input('Imię ucznia: ').strip()
    if uczen not in dane:
        print('Nie znaleziono ucznia.')
    elif not dane[uczen]:
        print('Uczeń nie ma ocen — nie można obliczyć średniej.')
    else:
        srednia = sum(dane[uczen]) / len(dane[uczen])
        print(f'Średnia ucznia {uczen}: {srednia:.2f}')


def pokaz_wszystkich(dane):
    if not dane:
        print('Dziennik jest pusty.')
        return
    for uczen, oceny in dane.items():
        print(f'{uczen}: {oceny}')


def usun_ucznia(dane):
    uczen = input('Imię ucznia do usunięcia: ').strip()
    if uczen not in dane:
        print('Nie znaleziono ucznia.')
        return
    del dane[uczen]
    if zapisz_dane(dane):
        print('Uczeń został usunięty.')


def main():
    dane = wczytaj_dane()
    if dane is None:
        return
    while True:
        print('\n=== DZIENNIK OCEN ===')
        print('1. Dodaj ocenę')
        print('2. Pokaż oceny ucznia')
        print('3. Oblicz średnią ucznia')
        print('4. Pokaż wszystkich uczniów')
        print('5. Usuń ucznia')
        print('6. Zakończ')
        wybor = input('Wybór: ').strip()
        if wybor == '1':
            dodaj_ocene(dane)
        elif wybor == '2':
            pokaz_oceny(dane)
        elif wybor == '3':
            policz_srednia(dane)
        elif wybor == '4':
            pokaz_wszystkich(dane)
        elif wybor == '5':
            usun_ucznia(dane)
        elif wybor == '6':
            print('Do widzenia!')
            break
        else:
            print('Nieznana opcja menu.')


if __name__ == '__main__':
    main()
```

### Omówienie krok po kroku

1. `import json` udostępnia funkcje do odczytu i zapisu JSON.
2. `wczytaj_dane()` próbuje otworzyć istniejący plik. Brak pliku oznacza **pierwsze uruchomienie**, więc tworzymy pusty słownik `{}` wyłącznie w pamięci programu.
3. `json.load()` zamienia treść JSON na obiekty Pythona. Następnie sprawdzamy, czy otrzymaliśmy słownik, czy nazwy uczniów są niepustymi napisami i czy każda lista zawiera oceny całkowite 1–6.
4. Gdy plik jest uszkodzony, `wczytaj_dane()` zwraca `None`; `main()` kończy działanie, zanim ktokolwiek wywoła funkcję zapisu. **Nie zastępujemy uszkodzonego pliku pustym słownikiem.**
5. `dodaj_ocene()` sprawdza, czy imię nie jest puste i czy podano liczbę całkowitą z właściwego przedziału. Nowy uczeń otrzymuje pustą listę, do której dopisywana jest ocena.
6. `pokaz_oceny()` rozpoznaje ucznia nieobecnego w słowniku oraz ucznia z pustą listą ocen.
7. `policz_srednia()` dzieli sumę ocen przez ich liczbę dopiero po upewnieniu się, że lista nie jest pusta.
8. `usun_ucznia()` usuwa wpis przez `del`, ale tylko gdy klucz istnieje.
9. `zapisz_dane()` tworzy czytelny plik JSON przez `json.dump(..., ensure_ascii=False, indent=2)`.
10. Pętla `while True` pokazuje menu wielokrotnie, a `break` kończy program po wybraniu opcji 6.

**Ważne ograniczenie:** wzorcowe rozwiązanie chroni przed **nadpisaniem pliku przy błędzie odczytu lub nieprawidłowej strukturze danych**. Nie realizuje natomiast atomowego zapisu, więc awaria systemu dokładnie podczas zapisywania pliku może go uszkodzić. Takie zabezpieczenia pojawią się dopiero w dalszym etapie kursu.

### Punktacja projektu — 30 punktów

| Element | Przyznaj punkty, gdy... | Maks. |
|---|---|---:|
| Menu i zakończenie | Jest powtarzalne menu i działa zakończenie bez błędu. | 4 |
| Dodawanie ocen | Uczeń jest tworzony w razie potrzeby; poprawne oceny są dodawane; puste imię, tekst oraz oceny spoza 1–6 są odrzucane. | 6 |
| Odczyt ocen | Działa wyszukiwanie konkretnego ucznia i wyświetlenie wszystkich; brak ucznia nie powoduje błędu. | 4 |
| Średnia | Średnia jest poprawna i ma dwa miejsca po przecinku; brak ucznia i pusta lista są bezpieczne. | 4 |
| Usuwanie | Uczeń jest usuwany, a brak ucznia jest obsługiwany. | 3 |
| Trwałość JSON | Pierwsze uruchomienie działa bez pliku; program zapisuje i ponownie odczytuje dane. | 5 |
| Ochrona danych | Uszkodzony JSON lub nieprawidłowa struktura powodują bezpieczne zakończenie bez nadpisania. | 4 |
| **Razem** | | **30** |

### Testy sprawdzające projekt

| Test | Oczekiwane zachowanie |
|---|---|
| Brak `oceny.json` | Program uruchamia pusty dziennik. |
| Dodanie `Ola: 5, 4, 3` | Plik zawiera listę ocen `[5, 4, 3]`. |
| Obliczenie średniej Oli | Wynik `4.00`. |
| Ponowne uruchomienie | Zapisane oceny nadal są dostępne. |
| Wpisanie oceny `7` | Ocena zostaje odrzucona. |
| Wpisanie oceny `abc` | Program pokazuje komunikat, bez `traceback`. |
| Usunięcie Oli | Wpis znika i nie wraca po następnym uruchomieniu. |
| Plik `{to_nie_json` | Program przerywa pracę, a plik pozostaje nietknięty. |
| Plik `[]` zamiast słownika | Program przerywa pracę, bez nadpisania. |
| Plik `{"Ola": [9]}` | Program przerywa pracę, bez nadpisania. |

### Czytelne wyniki nie są jedynym kryterium

Jeżeli uczeń stosuje poprawne rozwiązanie bez dzielenia programu na tyle funkcji co przykład, nadal może otrzymać pełną liczbę punktów. Powinien jednak samodzielnie rozumieć, **co oznacza każda instrukcja** i **dlaczego wymagana jest obsługa brakującego albo uszkodzonego pliku**.

---

## Podsumowanie i dalsza nauka

Po zrealizowaniu tych zadań uczeń powinien umieć samodzielnie napisać prostą aplikację tekstową: przetwarzać dane, wykonywać obliczenia, wykorzystywać funkcje, zapisywać pliki i przewidywalnie reagować na typowe błędy.

Zanim rozpocznie poziom II, warto jeszcze raz przećwiczyć te zadania, w których popełniono błędy. Wynik egzaminu ma pokazać, co trzeba powtórzyć — nie wymaga odtwarzania wzorcowego kodu znak po znaku.

*Materiał sprawdzający — Python od zera, poziom I, lekcje 1–10.*
