# Python od zera — Lekcja 10

**Poziom:** nauka od podstaw  
**Temat:** obsługa błędów i debugowanie — jak rozpoznawać, wyjaśniać i naprawiać problemy w programach  
**Czas:** około 60–90 minut (teoria i podstawowe ćwiczenia; projekt oraz trudniejsze zadania mogą zająć dodatkowy czas)  
**Potrzebujesz:** Pythona 3 oraz edytora, np. Thonny lub Visual Studio Code.

> **Jak pracować z lekcją?** Nie ucz się nazw błędów na pamięć. Uruchamiaj przykłady, zmieniaj jedną rzecz naraz i czytaj komunikat, który otrzymasz. W części z zadaniami najpierw spróbuj samodzielnie, dopiero potem zajrzyj do rozwiązań. W ZIP znajdziesz gotowe pliki `.py` i dane do testów. Ta lekcja zakłada wyłącznie wiadomości z lekcji 1–9.

## Czego nauczysz się w tej lekcji?

Po zakończeniu lekcji będziesz umieć:

- rozpoznać różnicę między błędem składni, błędem podczas wykonania a błędem logicznym;
- przeczytać podstawowe informacje z komunikatu **traceback**;
- użyć `try` i `except` do obsługi przewidywalnych problemów;
- wybrać odpowiedni rodzaj wyjątku, np. `ValueError` lub `ZeroDivisionError`;
- wyjaśnić, kiedy wykonują się `else` i `finally`;
- sprawdzać dane za pomocą `if`, zamiast bez potrzeby wywoływać wyjątki;
- zgłosić własny błąd przez `raise ValueError(...)`;
- poprawić program przy użyciu `print()` i debuggera (krok po kroku);
- bezpieczniej wczytywać pliki tekstowe i JSON;
- rozwinąć **książkę kontaktów** o kontrolę błędów odczytu oraz ochronę przed nadpisaniem uszkodzonych danych;
- rozwiązać 10 zadań, zadanie dodatkowe i pytania o działanie programu.

---

## 1. Przypomnienie z poprzedniej lekcji

W lekcji 9 zapisywaliśmy słowniki do plików JSON:

```python
import json

kontakty = {"Ola": "123456789"}

with open("kontakty.json", "w", encoding="utf-8") as plik:
    json.dump(kontakty, plik, ensure_ascii=False, indent=2)
```

Program działa, gdy system może zapisywać plik. Co jednak, jeśli folder jest tylko do odczytu albo zabraknie miejsca na dysku?

Podobnie z odczytem:

```python
import json

with open("kontakty.json", "r", encoding="utf-8") as plik:
    kontakty = json.load(plik)
```

Ten program zadziała, jeśli plik istnieje i zawiera poprawny JSON. Gdy pliku nie ma, Python zgłosi `FileNotFoundError`. Gdy JSON jest niepoprawny, zwykle pojawi się `json.JSONDecodeError`.

**Cel dzisiejszej lekcji:** nie zakładać, że wszystko zawsze pójdzie dobrze. Program powinien rozpoznawać typowe problemy i świadomie na nie reagować.

---

## 2. Trzy rodzaje problemów w programie

### 2.1. Błąd składni — Python nie rozumie zapisu

W programie poniżej brakuje dwukropka po warunku:

```text
wiek = 16
if wiek >= 18
    print("Osoba pełnoletnia")
```

Wynikiem będzie błąd `SyntaxError`. Python nie potrafi poprawnie odczytać takiej instrukcji, więc nie rozpocznie zwykłego wykonywania programu.

**Jak naprawić?** Dopisz `:`:

```python
wiek = 16
if wiek >= 18:
    print("Osoba pełnoletnia")
```

Inne typowe błędy składni: brak domykającego nawiasu, niezamknięty cudzysłów, nieprawidłowe wcięcie (`IndentationError`).

### 2.2. Błąd podczas działania — wyjątek

Kod może być zapisany poprawnie, lecz podczas wykonania wystąpi problem:

```python
liczba = 10
wynik = liczba / 0
print(wynik)
```

Python przerwie zwykłe wykonywanie w miejscu `liczba / 0` i zgłosi wyjątek `ZeroDivisionError`. Instrukcja `print(wynik)` nie zostanie wykonana.

Wyjątek to **sygnał**, że wykonanie określonej operacji nie powiodło się. Możemy go obsłużyć w odpowiednim miejscu programu.

### 2.3. Błąd logiczny — program działa, ale wynik jest zły

```python
cena = 20
liczba_sztuk = 3
suma = cena + liczba_sztuk
print(suma)
```

Wynik: `23`. Program uruchomił się poprawnie, lecz za trzy sztuki po 20 zł powinien naliczyć `60` zł.

Wystarczy poprawić `+` na `*`. **W tym przypadku żaden `except` nam nie pomoże**, bo Python nie wie, jaki wynik miałeś na myśli.

| Rodzaj problemu | Przykład | Co zrobić? |
|---|---|---|
| Składniowy | Brak `:` po `if` | Poprawić zapis kodu |
| Wyjątek podczas działania | Dzielenie przez zero | Obsłużyć przewidywaną sytuację lub poprawić dane |
| Logiczny | Dodawanie zamiast mnożenia | Prześledzić obliczenia i poprawić algorytm |

---

## 3. Co oznacza komunikat `traceback`?

*Traceback* to informacja, dzięki której możemy ustalić, w którym miejscu program napotkał błąd i jak do niego doszło.

Przykładowy program zapisany w `srednia.py`:

```python
def policz_srednia(suma, liczba_ocen):
    return suma / liczba_ocen

wynik = policz_srednia(18, 0)
print(wynik)
```

Podczas wykonania zobaczysz komunikat podobny do tego (numery wierszy zależą od pliku):

```text
Traceback (most recent call last):
  File "srednia.py", line 4, in <module>
    wynik = policz_srednia(18, 0)
  File "srednia.py", line 2, in policz_srednia
    return suma / liczba_ocen
ZeroDivisionError: division by zero
```

**Jak go czytać?**

1. `ZeroDivisionError` — nazwa problemu: dzielenie przez zero.
2. `division by zero` — krótki opis.
3. `line 2` — w tym wierszu rzeczywiście nie udało się wykonać działania.
4. `line 4` — stąd wywołaliśmy funkcję, która doprowadziła do błędu.
5. `in policz_srednia` — nazwa funkcji, w której doszło do problemu.

**Wskazówka:** zacznij od ostatniej linijki błędu, a następnie spójrz na ostatni wpis ze swojego pliku. Przy dłuższych programach przeanalizuj także wcześniejsze wywołania funkcji.

### Ćwiczenie z debuggerem

Otwórz `programy/02_odczytaj_traceback.py`. Program ma ustawione `liczba_ocen = 4`. Zmień tę liczbę na `0`, uruchom program i spróbuj wyjaśnić komunikat. Następnie przywróć `4`.

---

## 4. Pierwsza obsługa wyjątku — `try` i `except`

Słowo `try` można rozumieć jako: **spróbuj wykonać tę instrukcję**.

Słowo `except` oznacza: **jeśli wystąpi wskazany błąd, wykonaj kod obsługi**.

```python
try:
    liczba = int(input("Podaj liczbę całkowitą: "))
    print(f"Dwa razy więcej: {liczba * 2}")
except ValueError:
    print("To nie jest poprawna liczba całkowita.")
```

Przebieg dla danych `7`:

```text
Podaj liczbę całkowitą: 7
Dwa razy więcej: 14
```

Przebieg dla danych `kot`:

```text
Podaj liczbę całkowitą: kot
To nie jest poprawna liczba całkowita.
```

### Dlaczego ten kod działa?

1. `input()` pobiera **tekst** wpisany przez użytkownika.
2. `int(...)` próbuje zmienić tekst na liczbę całkowitą.
3. Gdy zamiana się powiedzie, obliczamy i wypisujemy wynik.
4. Gdy zamiana się nie powiedzie, Python zgłasza `ValueError`.
5. Nasz `except ValueError` przechwytuje ten wyjątek i wyświetla czytelny komunikat.
6. Program może potem kontynuować pracę za blokiem `try/except`.

**Ważne:** gdy w danym miejscu `try` wystąpi wyjątek, pozostałe instrukcje w tym samym bloku `try` są pomijane. Python przechodzi do właściwego `except`.

### Dlaczego nie przechwytujemy każdego błędu?

`except ValueError` służy do obsługi konkretnego problemu. Nie ukrywa np. błędnie zapisanej nazwy zmiennej. To dobrze: takie błędy programista powinien zauważyć i poprawić.

---

## 5. Najczęściej spotykane wyjątki

| Wyjątek | Kiedy może wystąpić? | Przykład |
|---|---|---|
| `ValueError` | Wartość ma niewłaściwą postać lub jest niedozwolona | `int("kot")` |
| `ZeroDivisionError` | Dzielenie przez zero | `10 / 0` |
| `TypeError` | Użycie nieodpowiednich typów | `"5" + 2` |
| `IndexError` | Indeks listy poza zakresem | `[1, 2][5]` |
| `KeyError` | Brak klucza słownika | `{"a": 1}["b"]` |
| `FileNotFoundError` | Nie znaleziono otwieranego pliku | `open("brak.txt", "r")` |
| `PermissionError` | Brak odpowiednich uprawnień do pliku | Zapis do chronionego miejsca |
| `json.JSONDecodeError` | Niepoprawnie zapisany plik JSON | Zbędny przecinek w JSON |
| `OSError` | Inny problem związany z systemem lub plikiem | Błąd operacji wejścia/wyjścia |

Nie musisz ich teraz zapamiętywać. Warto jednak umieć rozpoznać nazwę w komunikacie błędu i skojarzyć ją z miejscem w programie.

### Uwaga na brakujący klucz

```python
kontakty = {"Ola": "123456789"}
print(kontakty.get("Jan", "Nie ma kontaktu"))
```

Wynik: `Nie ma kontaktu`.

**Nie każda nieobecna wartość wymaga wyjątku.** Często lepsze jest `get()`, sprawdzenie `if` albo poprawienie danych przed wykonaniem operacji.

---

## 6. Kilka wyjątków w jednym `try`

W kalkulatorze dzielenia mogą wystąpić dwie różne sytuacje:

- użytkownik wpisze tekst zamiast liczby;
- druga liczba będzie zerem.

```python
try:
    a = float(input("Pierwsza liczba: "))
    b = float(input("Druga liczba: "))
    wynik = a / b
except ValueError:
    print("Wpisz poprawne liczby.")
except ZeroDivisionError:
    print("Nie wolno dzielić przez zero.")
else:
    print(f"Wynik: {wynik:.2f}")
```

Przykłady:

| Dane | Co zobaczysz? |
|---|---|
| `12` i `4` | `Wynik: 3.00` |
| `12` i `0` | `Nie wolno dzielić przez zero.` |
| `kot` i `4` | `Wpisz poprawne liczby.` |

**Dlaczego dwa `except`?** Dzięki temu komunikat zależy od rzeczywistego problemu. W jednym `try` można umieścić kilka bloków `except`.

### Dwa rodzaje błędów obsługiwane tak samo

Możesz zapisać:

```python
try:
    wynik = 10 / int("0")
except (ValueError, ZeroDivisionError):
    print("Nie można wykonać obliczenia.")
```

To przydatne, gdy dla kilku znanych problemów odpowiedź programu ma być jednakowa. W nauce zwykle lepiej wyjaśniać je oddzielnie.

---

## 7. `else` — co zrobić po udanej próbie?

W bloku `try/except` słowo `else` działa nieco inaczej niż w instrukcji `if`.

Tutaj **`else` wykona się tylko wtedy, gdy w bloku `try` nie pojawi się wyjątek**.

```python
try:
    liczba = int(input("Liczba: "))
except ValueError:
    print("Błędne dane.")
else:
    print(f"Kwadrat liczby: {liczba ** 2}")
```

Po co `else`? Oddzielamy ryzykowną czynność (`int(...)`) od kodu, który ma być wykonany dopiero po jej sukcesie (`print(...)`). To ułatwia odczytanie programu i ogranicza obszar, w którym przechwytujemy wyjątki.

**Nie myl:** `else` przy `if` oznacza alternatywną gałąź warunku, a `else` przy `try` oznacza brak wyjątku.

---

## 8. `finally` — instrukcje wykonywane na zakończenie

Blok `finally` jest przeznaczony na czynności, które powinny się odbyć przy opuszczaniu konstrukcji `try` — niezależnie od tego, czy wystąpił wyjątek.

```python
try:
    liczba = int(input("Podaj dzielnik 10: "))
    print(10 / liczba)
except ValueError:
    print("Wpisz liczbę całkowitą.")
except ZeroDivisionError:
    print("Nie dzielimy przez zero.")
finally:
    print("Zakończono próbę obliczenia.")
```

Jeśli wpiszesz `2`, zobaczysz wynik `5.0` i tekst końcowy. Jeśli wpiszesz `0`, zobaczysz komunikat błędu i **również** tekst końcowy.

### Do czego używa się `finally`?

Na przykład do zwalniania zasobów, przywracania stanu lub wykonania porządkowania po operacji.

Dla plików jednak najczęściej korzystamy z `with open(...)`, bo `with` sam zajmuje się zamknięciem pliku — nawet gdy pojawi się błąd. Nie trzeba wtedy dopisywać `finally: plik.close()`.

**Ważny szczegół:** `finally` nie sprawia, że cały program jest „odporny na wszystkie błędy”. Nie zastępuje właściwego `except`. Zwykle uruchamia się także wtedy, gdy wyjątek nie został obsłużony, zanim zostanie przekazany dalej.

---

## 9. Blok `try`, `except`, `else`, `finally` w jednym programie

```python
try:
    a = float(input("Liczba A: "))
    b = float(input("Liczba B: "))
    wynik = a / b
except ValueError:
    print("Podaj dwie liczby.")
except ZeroDivisionError:
    print("Dzielnik nie może być zerem.")
else:
    print(f"Wynik: {wynik:.2f}")
finally:
    print("Koniec jednej próby.")
```

Prześledź trzy sytuacje:

| Wpisane wartości | `except` | `else` | `finally` |
|---|---|---|---|
| `8`, `2` | Nie | Tak | Tak |
| `8`, `0` | Tak (`ZeroDivisionError`) | Nie | Tak |
| `osiem`, `2` | Tak (`ValueError`) | Nie | Tak |

### Nie musisz zawsze używać wszystkich części

Najprostsza konstrukcja ma tylko `try` i `except`. `else` oraz `finally` dodajemy wtedy, gdy mają konkretny sens.

---

## 10. Kiedy lepiej użyć `if`, a nie `except`?

Nie każdy problem trzeba rozwiązywać przez przechwycenie wyjątku.

**Sprawdzenie przed dzieleniem:**

```python
liczba = 15
dzielnik = 0

if dzielnik == 0:
    print("Nie można dzielić przez zero.")
else:
    print(liczba / dzielnik)
```

Tutaj znamy dzielnik i możemy łatwo sprawdzić go wcześniej.

**Sprawdzenie obecności klucza:**

```python
oceny = {"Ola": 5}

if "Jan" in oceny:
    print(oceny["Jan"])
else:
    print("Nie ma oceny Jana.")
```

Najczęstszy podział zadań:

- `if` — gdy potrafimy łatwo sprawdzić warunek, np. czy wartość jest w zakresie;
- `try/except` — gdy wykonanie operacji może się nie powieść i samo sprawdzenie nie wystarcza, np. konwersja tekstu do liczby albo odczyt pliku.

Nie wykonuj ryzykownej operacji dwa razy: najpierw tylko „na próbę”, a później drugi raz. Lepiej wykonać ją raz, a wynik wykorzystać w `else` lub po bloku obsługi.

---

## 11. Pętla `while` i ponawianie pytania po błędzie

W programie szkolnym często chcemy poprosić o poprawienie danych zamiast kończyć pracę.

```python
while True:
    tekst = input("Podaj liczbę od 1 do 10: ")

    try:
        liczba = int(tekst)
    except ValueError:
        print("Wpisz liczbę całkowitą.")
        continue

    if liczba < 1 or liczba > 10:
        print("Liczba jest poza zakresem.")
        continue

    print(f"Przyjęto: {liczba}")
    break
```

### Jak działa program?

1. `while True` uruchamia pętlę, która trwa, dopóki jej nie przerwiemy.
2. `input()` pobiera tekst.
3. `int()` próbuje zamienić go na liczbę.
4. `except ValueError` obsługuje niepoprawny tekst.
5. `continue` przechodzi do kolejnego obiegu pętli.
6. `if` sprawdza dozwolony zakres od 1 do 10.
7. `break` kończy pętlę po poprawnym wyniku.

Zobacz, że **„nie jest liczbą” i „jest liczbą, ale poza zakresem” to dwa różne problemy**. Warto przedstawiać je użytkownikowi oddzielnie.

---

## 12. `raise` — gdy sami chcemy zgłosić wyjątek

Do tej pory wyjątki powstawały np. podczas wywołania `int()` lub dzielenia. Możemy również celowo zgłosić wyjątek, jeśli program wykryje niedozwoloną wartość.

```python
def sprawdz_wiek(wiek):
    if wiek < 0 or wiek > 130:
        raise ValueError("Wiek musi mieć od 0 do 130 lat.")
    return wiek

try:
    wiek = int(input("Podaj wiek: "))
    wynik = sprawdz_wiek(wiek)
except ValueError as blad:
    print(f"Niepoprawny wiek: {blad}")
else:
    print(f"Przyjęto wiek: {wynik}")
```

### Co oznacza `raise ValueError(...)`?

- `raise` — zgłoś wyjątek;
- `ValueError` — rodzaj problemu;
- tekst w nawiasie — opis, który pomoże zrozumieć przyczynę.

`except ValueError as blad` przechwytuje wyjątek i pozwala wyświetlić jego opis.

**Uwaga:** zgłoszenie wyjątku nie oznacza jego obsłużenia. Obsługę wykonujemy tam, gdzie naprawdę wiemy, jak odpowiedzieć na problem. W tym przykładzie robi to blok `except`.

---

## 13. Pliki i JSON — szczególnie ważne błędy

W lekcjach 8–9 nauczyliśmy się przechowywać dane na dysku. W tej lekcji wracamy do nich, ponieważ plik może:

- jeszcze nie istnieć;
- zawierać niepoprawne dane;
- być niedostępny ze względu na uprawnienia;
- istnieć, ale mieć inny format niż oczekiwany.

### Brak pliku — sytuacja czasem normalna

```python
import json

try:
    with open("kontakty.json", "r", encoding="utf-8") as plik:
        kontakty = json.load(plik)
except FileNotFoundError:
    kontakty = {}
    print("Nie ma jeszcze pliku. Zaczynamy od pustej książki.")
```

**Dlaczego to ma sens?** Jeśli użytkownik uruchamia książkę kontaktów po raz pierwszy, brak pliku może być normalną sytuacją.

### Niepoprawny JSON — to coś innego

```python
import json

try:
    with open("kontakty.json", "r", encoding="utf-8") as plik:
        kontakty = json.load(plik)
except FileNotFoundError:
    kontakty = {}
except json.JSONDecodeError:
    print("Plik ma błędny format JSON.")
    kontakty = None
```

Po czym poznajemy problem? W tym przypadku `kontakty is None` oznacza, że **nie można bezpiecznie kontynuować zapisu**. Program nie powinien potraktować uszkodzonego pliku tak, jakby po prostu nie było w nim kontaktów.

### Bardzo istotna zasada

**Nie zastępuj uszkodzonego pliku pustym słownikiem i nie zapisuj go automatycznie.** Mogłoby to spowodować utratę dotychczasowych danych. Rozsądniej jest zatrzymać operacje modyfikujące i poinformować użytkownika, że plik wymaga sprawdzenia.

### Poprawny JSON o złej strukturze

Plik zawierający:

```json
["Ola", "Jan"]
```

jest **poprawnym JSON-em**, ale nie jest słownikiem. Jeśli program oczekuje słownika `{ "Ola": "123..." }`, powinien sprawdzić `isinstance(dane, dict)`.

### Ostrzeżenie o zapisie

Obsługa `OSError` pozwala wyświetlić komunikat, gdy zapis się nie uda. Nie zapewnia jednak automatycznie odporności na wyłączenie komputera w połowie zapisu. Bardziej zaawansowane techniki (kopie zapasowe i zapis do pliku tymczasowego) omówimy w przyszłości. W tym projekcie przede wszystkim **nie nadpisujemy pliku, którego nie udało się prawidłowo odczytać**.

---

## 14. Debugowanie — szukanie błędów krok po kroku

*Debugowanie* to proces ustalania, dlaczego program działa niepoprawnie, i poprawiania przyczyny problemu.

### Metoda A — wypisuj wartości zmiennych

```python
cena = 15
ilosc = 4
suma = cena + ilosc

print("DEBUG — cena:", cena)
print("DEBUG — ilość:", ilosc)
print("DEBUG — suma:", suma)
```

Program pokaże `15`, `4` i `19`. Przy kupowaniu czterech produktów po 15 zł oczekujemy jednak 60 zł. Odczytując wartości, widzimy, że błąd leży w działaniu `+`, a nie we wprowadzonych liczbach.

**Poprawka:** `suma = cena * ilosc`.

### Metoda B — debugger w edytorze

W Thonny możesz przejść do debugowania programu krok po kroku (przycisk debugowania w edytorze). W VS Code można ustawić punkt zatrzymania (*breakpoint*) i uruchomić debugowanie.

Zasada jest podobna niezależnie od edytora:

1. Otwórz program z co najmniej kilkoma instrukcjami.
2. Ustaw zatrzymanie na problematycznej linijce.
3. Uruchom debugowanie.
4. Wykonuj kolejne instrukcje pojedynczo.
5. Obserwuj wartości zmiennych przed i po obliczeniu.
6. Zmień błędny fragment i uruchom program ponownie.

### Metoda C — minimalny przykład

Jeżeli program ma 200 linijek, nie próbuj od razu analizować całości. Wyodrębnij kilka instrukcji, które powodują błąd, na przykład:

```python
tekst = "3.5"
liczba = int(tekst)
print(liczba)
```

Ten przykład daje `ValueError`, ponieważ `int()` nie przyjmuje zapisu ułamka dziesiętnego w takim tekście. Jeśli chcesz otrzymać `3.5`, użyj `float(tekst)`.

### Cztery pytania pomocnicze

- Co dokładnie **powinno** się wydarzyć?
- Co **rzeczywiście** się wydarzyło?
- Jaka jest wartość najważniejszych zmiennych tuż przed błędem?
- Czy mogę odtworzyć błąd, wpisując te same dane?

---

## 15. Typowe błędy początkujących

### Błąd 1 — `except:` przechwytuje za wiele

Nie stosuj bez potrzeby samego `except:`. Może ukryć również problemy, których nie zamierzałeś obsługiwać. Zamiast tego wybieraj konkretne typy, np. `except ValueError:`.

### Błąd 2 — `except Exception:` bez uzasadnienia

Taka konstrukcja potrafi ukrywać błędy programistyczne. W prostych ćwiczeniach najlepiej przechwytywać **tylko przewidywane rodzaje problemów**.

### Błąd 3 — pusty `except`

```python
try:
    print(int("kot"))
except ValueError:
    pass
```

Program przemilczy błąd. Podczas nauki to prawie zawsze zły pomysł, bo nie wiesz, dlaczego nie otrzymałeś wyniku.

### Błąd 4 — nieprawidłowe umiejscowienie `try`

Jeżeli zapiszesz:

```python
liczba = int(input("Liczba: "))
try:
    wynik = 10 / liczba
except ZeroDivisionError:
    print("Dzielnik równy zero.")
```

wpisanie słowa `kot` zgłosi `ValueError` **przed wejściem do `try`**. Jeśli chcesz obsłużyć konwersję, ona również musi znajdować się w odpowiednim bloku `try`.

### Błąd 5 — mylenie naprawy programu z ukryciem błędu

Wyświetlenie komunikatu z `except` nie rozwiązuje automatycznie problemu logicznego, np. błędnego wzoru na pole koła. Trzeba znaleźć i naprawić rzeczywistą przyczynę.

### Błąd 6 — zakładanie, że `try/except` naprawi każdy `SyntaxError`

Zwykły program z niepoprawną składnią musi zostać poprawiony, zanim Python będzie mógł go uruchomić. Obsługa wyjątków nie zastąpi poprawnej składni.

### Błąd 7 — niezrozumienie miejsca zapisu pliku

Ścieżka `kontakty.json` odnosi się do bieżącego katalogu roboczego. Jeśli plik „zniknął”, sprawdź folder, z którego uruchamiany jest program.

### Błąd 8 — założenie, że każde JSON to słownik

`json.load()` może zwrócić listę, napis, liczbę, `True`, `False` lub `None`, zależnie od zawartości. Sprawdzaj strukturę danych, jeśli jej oczekujesz.

---

## 16. Projekt główny — książka kontaktów odporna na typowe błędy

W lekcji 9 tworzyliśmy książkę kontaktów w pliku JSON. Teraz rozwiniemy ją o:

- bezpieczniejsze wczytywanie przy pierwszym uruchomieniu;
- odmowę nadpisania niepoprawnego pliku JSON;
- sprawdzenie, czy odczytana wartość jest słownikiem;
- sprawdzenie, czy nazwy i numery są tekstami;
- czytelny komunikat o błędzie zapisu;
- możliwość dodawania, wyszukiwania, wyświetlania i usuwania kontaktów.

### Krok A — wczytanie danych

```python
import json

PLIK = "kontakty.json"

def wczytaj_kontakty():
    try:
        with open(PLIK, "r", encoding="utf-8") as plik:
            dane = json.load(plik)
    except FileNotFoundError:
        return {}
    except (json.JSONDecodeError, UnicodeError, OSError) as blad:
        print(f"Nie można odczytać pliku: {blad}")
        return None

    if not isinstance(dane, dict):
        print("Plik nie zawiera słownika.")
        return None

    for imie, telefon in dane.items():
        if not isinstance(imie, str) or not isinstance(telefon, str):
            print("Niepoprawna struktura danych kontaktu.")
            return None

    return dane
```

**Co zwraca funkcja?**

- `{}` — gdy pliku nie ma i możemy zacząć od zera;
- słownik z kontaktami — gdy odczyt był poprawny;
- `None` — gdy napotkaliśmy problem i powinniśmy przerwać możliwość zapisu.

Dzięki temu nie mylimy pustej książki kontaktów z błędnie odczytanym plikiem.

### Krok B — zapis danych

```python
def zapisz_kontakty(kontakty):
    try:
        with open(PLIK, "w", encoding="utf-8") as plik:
            json.dump(kontakty, plik, ensure_ascii=False, indent=2)
    except OSError as blad:
        print(f"Nie udało się zapisać: {blad}")
        return False
    return True
```

`return True` oznacza, że zapis zakończył się bez zgłoszenia błędu przez Pythona. `return False` oznacza niepowodzenie zapisu.

### Krok C — kompletny program

Poniżej znajduje się całe rozwiązanie. W archiwum ZIP zapisano je jako `programy/08_ksiazka_kontaktow_ostrozna.py`. Nie trzeba przepisywać go ręcznie, ale warto przeanalizować każdą funkcję.

```python
"""Książka kontaktów. Błędnego pliku nie zastępujemy pustymi danymi."""
import json

PLIK = "kontakty.json"


def wczytaj_kontakty():
    try:
        with open(PLIK, "r", encoding="utf-8") as plik:
            dane = json.load(plik)
    except FileNotFoundError:
        return {}
    except (json.JSONDecodeError, UnicodeError, OSError) as blad:
        print(f"Nie można odczytać kontaktów: {blad}")
        return None

    if not isinstance(dane, dict):
        print("Plik nie zawiera słownika kontaktów.")
        return None
    for imie, telefon in dane.items():
        if not isinstance(imie, str) or not isinstance(telefon, str):
            print("Plik zawiera nieprawidłowe dane kontaktu.")
            return None
    return dane


def zapisz_kontakty(kontakty):
    try:
        with open(PLIK, "w", encoding="utf-8") as plik:
            json.dump(kontakty, plik, ensure_ascii=False, indent=2)
    except OSError as blad:
        print(f"Zapis nie powiódł się: {blad}")
        return False
    return True


def pokaz_menu():
    print("\n=== KSIĄŻKA KONTAKTÓW ===")
    print("1. Dodaj lub zmień kontakt")
    print("2. Znajdź kontakt")
    print("3. Pokaż kontakty")
    print("4. Usuń kontakt")
    print("5. Zakończ")


def main():
    kontakty = wczytaj_kontakty()
    if kontakty is None:
        print("Program kończy pracę, aby nie nadpisać uszkodzonego pliku.")
        return

    while True:
        pokaz_menu()
        wybor = input("Wybór: ").strip()

        if wybor == "1":
            imie = input("Imię: ").strip()
            telefon = input("Telefon: ").strip()
            if not imie or not telefon:
                print("Imię i telefon nie mogą być puste.")
                continue
            nowe = kontakty.copy()
            nowe[imie] = telefon
            if zapisz_kontakty(nowe):
                kontakty = nowe
                print("Kontakt zapisany.")
        elif wybor == "2":
            imie = input("Kogo szukasz? ").strip()
            print(kontakty.get(imie, "Nie znaleziono kontaktu."))
        elif wybor == "3":
            if not kontakty:
                print("Brak kontaktów.")
            for imie, telefon in sorted(kontakty.items()):
                print(f"{imie}: {telefon}")
        elif wybor == "4":
            imie = input("Kogo usunąć? ").strip()
            if imie not in kontakty:
                print("Nie ma takiego kontaktu.")
                continue
            nowe = kontakty.copy()
            del nowe[imie]
            if zapisz_kontakty(nowe):
                kontakty = nowe
                print("Kontakt usunięty.")
        elif wybor == "5":
            print("Do zobaczenia!")
            break
        else:
            print("Wybierz liczbę od 1 do 5.")


if __name__ == "__main__":
    main()
```

### Krok D — śledzimy przykład krok po kroku

Załóżmy, że uruchamiamy książkę kontaktów po raz pierwszy.

1. `main()` wywołuje `wczytaj_kontakty()`.
2. Funkcja próbuje otworzyć `kontakty.json`.
3. Pliku nie ma, więc pojawia się `FileNotFoundError`.
4. Blok `except FileNotFoundError` zwraca pusty słownik `{}`.
5. Program pokazuje menu. Wpisujemy `1`, potem `Ola` i `123456789`.
6. `nowe = kontakty.copy()` tworzy kopię słownika.
7. W kopii zapisujemy nowy kontakt, a `zapisz_kontakty(nowe)` próbuje utrwalić go w JSON.
8. Gdy operacja się powiedzie, `kontakty = nowe` aktualizuje dane w pamięci programu.
9. Po ponownym uruchomieniu dane będą odczytane z zapisanego pliku.

### Jak sprawdzić działanie programu?

**Test 1 — nowy plik:** uruchom program w pustym folderze. Dodaj kontakt, zamknij program, uruchom ponownie i sprawdź, czy kontakt istnieje.

**Test 2 — usunięcie:** usuń kontakt, zakończ program i po ponownym uruchomieniu sprawdź, czy został usunięty.

**Test 3 — uszkodzony JSON:** w osobnym testowym folderze utwórz plik `kontakty.json` z tekstem:

```text
{"Ola": "123456789",}
```

To niepoprawny JSON, ponieważ po ostatniej wartości jest zbędny przecinek. Program powinien wyświetlić błąd i zakończyć pracę **bez nadpisywania zawartości**.

**Test 4 — poprawny JSON, ale nie słownik:** zapisz w `kontakty.json` tekst `[]`. Program powinien rozpoznać niewłaściwą strukturę i przerwać pracę.

> **Ważne:** zanim zaczniesz eksperymentować z błędnymi plikami, użyj folderu testowego. Nigdy nie ucz się obsługi błędów na jedynej kopii ważnych danych.

### Co oznacza `if __name__ == "__main__":`?

W kompletnym programie znajduje się konstrukcja:

```python
if __name__ == "__main__":
    main()
```

Na razie wystarczy wiedzieć, że podczas zwykłego uruchamiania tego pliku wywołuje ona funkcję `main()`. Mechanizm dokładniej poznamy w późniejszej lekcji dotyczącej organizowania programów w moduły.

---

## 17. Mini-projekt — sprawdzenie wieku i czytelne komunikaty

Ten mniejszy projekt łączy konwersję danych, kontrolę zakresu i własny wyjątek.

```python
def sprawdz_wiek(wiek):
    if wiek < 0 or wiek > 130:
        raise ValueError("Wiek poza dozwolonym zakresem.")
    return wiek

try:
    tekst = input("Podaj wiek: ")
    wiek = sprawdz_wiek(int(tekst))
except ValueError as blad:
    print(f"Błąd danych: {blad}")
else:
    print(f"Przyjęto wiek: {wiek}")
finally:
    print("Sprawdzanie zakończone.")
```

### Trzy testy

- Wpisz `15` — program zaakceptuje wiek i wypisze tekst końcowy.
- Wpisz `-2` — funkcja `sprawdz_wiek` zgłosi `ValueError`.
- Wpisz `ala` — wyjątek zgłosi `int()`, a blok `except` go przechwyci.

**Zwróć uwagę:** te dwa ostatnie przypadki prowadzą do tego samego bloku `except`, ale mają różne przyczyny. Dzięki `as blad` zobaczysz opis każdej z nich.

---

## 18. Dobre nawyki podczas rozwiązywania problemów

1. Czytaj końcowy wiersz tracebacka, a potem wskazaną linijkę kodu.
2. Zapisz lub zapamiętaj dane, które spowodowały błąd — spróbuj go odtworzyć.
3. Sprawdź wartości zmiennych przed problematycznym miejscem.
4. Wybieraj konkretne wyjątki, zamiast ukrywać wszystkie błędy.
5. Umieszczaj w `try` tylko operacje, które rzeczywiście mogą spowodować przewidywany problem.
6. Używaj `if` do prostego sprawdzania warunków, np. przedziału ocen.
7. Testuj także nietypowe wartości: zero, puste pole, tekst zamiast liczby, brak pliku.
8. Przed próbami na plikach wykonuj kopie lub pracuj na testowych danych.
9. Po poprawieniu kodu sprawdź również przypadki, które działały wcześniej.
10. Nie poprawiaj na oślep wielu linijek naraz — zmień jedną rzecz i uruchom program ponownie.

---

## 19. Sprawdź, czy rozumiesz pojęcia

Odpowiedz własnymi słowami, bez zaglądania do wcześniejszych rozdziałów:

1. Co to jest wyjątek i kiedy powstaje?
2. Czym różni się `SyntaxError` od `ValueError`?
3. Dlaczego przy `int(input(...))` może pojawić się `ValueError`?
4. Co robi blok `except ZeroDivisionError`?
5. Kiedy wykona się `else` po `try`?
6. Do czego służy `finally`?
7. Co oznacza `raise ValueError("...")`?
8. Dlaczego `except:` bez nazwy wyjątku nie jest dobrym domyślnym rozwiązaniem?
9. Czym różni się brak pliku od uszkodzonego pliku JSON?
10. Jak odnaleźć przyczynę błędnego wyniku, kiedy program nie zgłasza żadnego wyjątku?

Jeśli któreś pytanie sprawia trudność, wróć do odpowiedniego fragmentu i uruchom przykład jeszcze raz.

---

## 20. Zadania do samodzielnego wykonania

**Zasada:** do tego miejsca nie zaglądaj do rozwiązań. Napisz programy samodzielnie. Korzystaj ze znanych już instrukcji: `input`, `print`, `int`, `float`, `if`, `for`, `while`, `def`, `return`, `with open`, `json`, `try` i `except`.

### Zadanie 1 — Podwojona liczba (łatwe)

Napisz program, który pyta o liczbę całkowitą. Jeśli użytkownik wpisze poprawną liczbę, wypisz jej podwojoną wartość. Jeśli wpisze słowo, pokaż komunikat `To nie jest liczba całkowita.` zamiast kończyć program błędem.

**Przykład:** wejście `8` → wynik `16`; wejście `kot` → komunikat błędu.

**Podpowiedź:** `try`, `int()`, `except ValueError`, `else`.

### Zadanie 2 — Dzielenie dwóch liczb (łatwe)

Wczytaj dwie liczby typu `float`, wykonaj dzielenie i wyświetl wynik z dwoma miejscami po przecinku. Obsłuż **oddzielnie** niepoprawną liczbę i dzielenie przez zero.

**Przykład:** `9` i `3` → `3.00`; `9` i `0` → komunikat o zerze.

### Zadanie 3 — Ocena szkolna (łatwe)

Napisz funkcję `sprawdz_ocene(ocena)`. Dopuszczalne wartości to liczby całkowite od 1 do 6. Jeśli ocena jest poza zakresem, użyj `raise ValueError(...)`. Pobierz ocenę przez `input()` i przechwyć błędne dane.

**Przykład:** `5` → `Ocena przyjęta.`; `8` → informacja o niedozwolonej wartości.

### Zadanie 4 — Kontrola wieku (średnie)

Zapytaj użytkownika o wiek. Musi być liczbą całkowitą od 0 do 130. Oddziel komunikat o błędnej konwersji od informacji, że liczba jest poza zakresem. Po każdej próbie wyświetl `Zakończono sprawdzanie wieku.` dzięki `finally`.

### Zadanie 5 — Notatnik (średnie)

Zapytaj o krótką notatkę i dopisz ją jako nową linię do pliku `notatki.txt` (tryb `"a"`). W razie problemu z zapisem pokaż opis błędu. Po udanym zapisie wypisz `Notatkę zapisano.`

**Podpowiedź:** `with open(..., "a", encoding="utf-8")` i `except OSError as blad`.

### Zadanie 6 — Otwórz wskazany plik (średnie)

Zapytaj o nazwę pliku tekstowego, a następnie spróbuj wypisać jego zawartość. Jeśli plik nie istnieje, pokaż `Nie ma takiego pliku.`. Inny problem związany z otwieraniem pliku zgłoś użytkownikowi czytelnym tekstem.

### Zadanie 7 — Kontrola pliku JSON (średnie)

Spróbuj odczytać `ustawienia.json`. Jeśli pliku nie ma, pokaż odpowiedni komunikat. Jeśli JSON jest niepoprawny, **nie nadpisuj go**. Jeśli odczyt się powiedzie, sprawdź, czy główną wartością jest słownik.

**Przykład błędnego pliku:** `{"tryb": "ciemny",}`.

### Zadanie 8 — Suma tylko poprawnych liczb (średnie)

Masz listę:

```python
dane = ["12", "kot", "5", "-3", "2.5", "20"]
```

Zsumuj tylko elementy, które można zamienić przez `int()`. Dla niepoprawnych elementów pokaż `Pominięto: ...`. Na końcu wypisz sumę i liczbę pominiętych elementów.

**Wynik oczekiwany:** suma `34`, pominięte elementy: `2`.

**Podpowiedź:** `for`, `try/except`, `continue`, dwa liczniki.

### Zadanie 9 — Pytaj aż do skutku (trudniejsze)

W pętli `while` pytaj użytkownika o **liczbę całkowitą od 1 do 10**. Jeśli wpisze słowo lub wartość poza zakresem, pokaż odpowiedni komunikat i zapytaj ponownie. Program kończy się dopiero po otrzymaniu poprawnej liczby.

**Przykład:** `kot` → błąd, `15` → poza zakresem, `7` → sukces.

### Zadanie 10 — Menu z kontrolą błędów (trudniejsze)

Stwórz menu:

```text
1. Powitaj
2. Wypisz kwadrat liczby
3. Zakończ
```

Program ma działać w pętli. Niepoprawny numer opcji lub tekst zamiast liczby nie mogą kończyć działania programu. W opcji 2 pobierz liczbę `float` i pokaż kwadrat z dokładnością do dwóch miejsc po przecinku. Przy błędzie konwersji pokaż komunikat i wróć do menu.

### Zadanie dodatkowe — Dziennik ocen w JSON (dla chętnych)

Napisz program przechowujący oceny w pliku `oceny.json` jako listę, np. `[5, 4, 6]`. Przy pierwszym uruchomieniu brak pliku oznacza pustą listę. Jeśli plik jest uszkodzony albo zawiera wartości inne niż całkowite oceny 1–6, program nie powinien go nadpisywać. Po poprawnym odczycie poproś o jedną nową ocenę, dopisz ją, zapisz listę i wyświetl średnią.

**To zadanie łączy materiał z lekcji 4, 5, 8, 9 i 10.**

---

## 21. Co wyświetli ten program? — sprawdź rozumienie

**Zasada:** najpierw odpowiedz bez uruchamiania. Dopiero potem sprawdź rozwiązania w rozdziale 23.

### Pytanie 1

```python
try:
    x = int("6")
    print(x + 4)
except ValueError:
    print("Błąd")
```

### Pytanie 2

```python
try:
    x = int("kot")
    print("A")
except ValueError:
    print("B")
print("C")
```

### Pytanie 3

```python
try:
    print(8 / 2)
except ZeroDivisionError:
    print("Błąd")
else:
    print("Sukces")
finally:
    print("Koniec")
```

### Pytanie 4

```python
try:
    print(5 / 0)
except ZeroDivisionError:
    print("Zero")
else:
    print("OK")
finally:
    print("Zamknięcie")
```

### Pytanie 5

```python
wynik = 0
for tekst in ["4", "x", "3"]:
    try:
        wynik += int(tekst)
    except ValueError:
        continue
print(wynik)
```

### Pytanie 6

```python
def sprawdz(liczba):
    if liczba < 0:
        raise ValueError("Ujemna")
    return liczba * 2

try:
    print(sprawdz(-2))
except ValueError as blad:
    print(blad)
```

---

## 22. Rozwiązania zadań — zajrzyj po samodzielnej próbie

Poniższe rozwiązania są **przykładami**, a nie jedynymi prawidłowymi sposobami. Gdy Twój program spełnia warunki zadania, może wyglądać nieco inaczej.

### Rozwiązanie 1

```python
try:
    liczba = int(input("Podaj liczbę całkowitą: "))
except ValueError:
    print("To nie jest liczba całkowita.")
else:
    print(f"Podwojona liczba: {liczba * 2}")
```

**Dlaczego to działa?** `int()` może zgłosić `ValueError`. Instrukcja z mnożeniem jest w `else`, więc wykona się tylko po udanej konwersji.

### Rozwiązanie 2

```python
try:
    a = float(input("Pierwsza liczba: "))
    b = float(input("Druga liczba: "))
    print(f"Wynik: {a / b:.2f}")
except ValueError:
    print("Wpisz liczby, np. 12 lub 2.5.")
except ZeroDivisionError:
    print("Nie można dzielić przez zero.")
```

**Dlaczego to działa?** `ValueError` informuje o złej postaci liczby. `ZeroDivisionError` występuje dopiero podczas dzielenia, gdy dzielnik jest zerem.

### Rozwiązanie 3

```python
def sprawdz_ocene(ocena):
    if ocena < 1 or ocena > 6:
        raise ValueError("Ocena musi być od 1 do 6.")
    return ocena

try:
    ocena = int(input("Ocena: "))
    sprawdz_ocene(ocena)
except ValueError as blad:
    print(f"Błąd: {blad}")
else:
    print("Ocena przyjęta.")
```

**Dlaczego to działa?** Funkcja sprawdza **zakres** i przez `raise` zgłasza niedozwoloną ocenę. `int()` niezależnie pilnuje poprawnej postaci danych.

### Rozwiązanie 4

```python
try:
    wiek = int(input("Wiek: "))
except ValueError:
    print("Wiek musi być liczbą całkowitą.")
else:
    if 0 <= wiek <= 130:
        print("Wiek poprawny.")
    else:
        print("Wiek poza dozwolonym zakresem.")
finally:
    print("Zakończono sprawdzanie wieku.")
```

**Dlaczego to działa?** `except ValueError` obsługuje błędny tekst. `else` działa po poprawnym `int()`, a `finally` wyświetla komunikat niezależnie od wyniku.

### Rozwiązanie 5

```python
wiadomosc = input("Wpisz krótką notatkę: ")
try:
    with open("notatki.txt", "a", encoding="utf-8") as plik:
        plik.write(wiadomosc + "\n")
except OSError as blad:
    print(f"Nie udało się zapisać notatki: {blad}")
else:
    print("Notatkę zapisano.")
```

**Dlaczego to działa?** Tryb `a` dodaje tekst na końcu pliku. `OSError` sygnalizuje niepowodzenie zapisu, natomiast `else` pokazuje sukces.

### Rozwiązanie 6

```python
nazwa = input("Podaj nazwę pliku: ").strip()
try:
    with open(nazwa, "r", encoding="utf-8") as plik:
        print(plik.read())
except FileNotFoundError:
    print("Nie ma takiego pliku.")
except OSError as blad:
    print(f"Nie udało się odczytać pliku: {blad}")
```

**Dlaczego to działa?** `FileNotFoundError` ma osobny komunikat. Inne błędy wejścia/wyjścia trafiają do `except OSError`.

### Rozwiązanie 7

```python
import json

try:
    with open("ustawienia.json", "r", encoding="utf-8") as plik:
        ustawienia = json.load(plik)
except FileNotFoundError:
    print("Nie znaleziono ustawień.")
except (json.JSONDecodeError, UnicodeError):
    print("Plik ustawień jest uszkodzony. Nie zapisujemy nowego.")
else:
    if isinstance(ustawienia, dict):
        print("Wczytano ustawienia:", ustawienia)
    else:
        print("Oczekiwano słownika w JSON.")
```

**Dlaczego to działa?** Brak pliku i uszkodzony JSON to inne przypadki. W razie błędu składni JSON nie zapisujemy pustej zawartości do pliku. Dodatkowo sprawdzamy typ odczytanej wartości.

### Rozwiązanie 8

```python
dane = ["12", "kot", "5", "-3", "2.5", "20"]
suma = 0
błędy = 0
for tekst in dane:
    try:
        liczba = int(tekst)
    except ValueError:
        błędy += 1
        print(f"Pominięto: {tekst}")
        continue
    suma += liczba
print(f"Suma: {suma}")
print(f"Pominięto wartości: {błędy}")
```

**Dlaczego to działa?** Każdy napis jest zamieniany przez `int()` w osobnej próbie. Niepowodzenie zwiększa licznik błędów, a `continue` pomija dodawanie tego elementu.

### Rozwiązanie 9

```python
while True:
    tekst = input("Podaj liczbę od 1 do 10: ")
    try:
        liczba = int(tekst)
    except ValueError:
        print("To nie jest liczba całkowita.")
        continue
    if not 1 <= liczba <= 10:
        print("Liczba musi być od 1 do 10.")
        continue
    print("Dziękuję!", liczba)
    break
```

**Dlaczego to działa?** W pętli osobno wykrywamy błędną konwersję i liczbę spoza zakresu. `break` wykonuje się wyłącznie po poprawnym wejściu.

### Rozwiązanie 10

```python
while True:
    print("1. Powitaj\n2. Wypisz kwadrat liczby\n3. Zakończ")
    try:
        wybor = int(input("Wybór: "))
    except ValueError:
        print("Podaj numer opcji.")
        continue
    if wybor == 1:
        print("Cześć!")
    elif wybor == 2:
        try:
            liczba = float(input("Liczba: "))
        except ValueError:
            print("Wpisz poprawną liczbę.")
        else:
            print(f"Kwadrat: {liczba ** 2:.2f}")
    elif wybor == 3:
        print("Koniec programu.")
        break
    else:
        print("Nie ma takiej opcji.")
```

**Dlaczego to działa?** Menu działa w nieskończonej pętli, dopóki użytkownik nie wybierze `3`. Błąd w opcji 2 nie zatrzymuje reszty aplikacji.

### Rozwiązanie zadania dodatkowego

```python
import json

PLIK = "oceny.json"

def wczytaj_oceny():
    try:
        with open(PLIK, "r", encoding="utf-8") as plik:
            oceny = json.load(plik)
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, UnicodeError, OSError) as blad:
        print(f"Nie można wczytać ocen: {blad}")
        return None
    if not isinstance(oceny, list) or any(
        type(ocena) is not int or not 1 <= ocena <= 6 for ocena in oceny
    ):
        print("Plik ma nieprawidłową strukturę ocen.")
        return None
    return oceny


def zapisz_oceny(oceny):
    try:
        with open(PLIK, "w", encoding="utf-8") as plik:
            json.dump(oceny, plik, indent=2)
    except OSError as blad:
        print(f"Zapis się nie powiódł: {blad}")
        return False
    return True


def main():
    oceny = wczytaj_oceny()
    if oceny is None:
        print("Zakończono pracę bez zapisywania, aby nie nadpisać pliku.")
        return
    print("Wcześniejsze oceny:", oceny)
    try:
        nowa = int(input("Podaj nową ocenę 1–6: "))
    except ValueError:
        print("Ocena musi być liczbą całkowitą.")
        return
    if not 1 <= nowa <= 6:
        print("Ocena musi być od 1 do 6.")
        return
    nowe_oceny = oceny + [nowa]
    if zapisz_oceny(nowe_oceny):
        print(f"Zapisano. Średnia: {sum(nowe_oceny) / len(nowe_oceny):.2f}")


if __name__ == "__main__":
    main()
```

**Dlaczego to działa?** Wczytanie zwraca `None`, jeśli plik jest uszkodzony lub ma nieprawidłowe oceny. Wtedy program kończy się bez zapisu. Przy poprawnej ocenie tworzymy nową listę, zapisujemy ją, a po udanym zapisie obliczamy średnią.

---

## 23. Odpowiedzi — „Co wyświetli ten program?”

### Pytanie 1

```text
10
```

`int("6")` działa prawidłowo. Nie występuje wyjątek, więc `except` zostaje pominięty.

### Pytanie 2

```text
B
C
```

Zamiana `"kot"` na liczbę powoduje `ValueError`, dlatego `print("A")` nie zostaje wykonane. Po obsłudze błędu program przechodzi do `print("C")`.

### Pytanie 3

```text
4.0
Sukces
Koniec
```

Dzielenie `8 / 2` nie powoduje wyjątku. Wykonuje się `else`, a później `finally`.

### Pytanie 4

```text
Zero
Zamknięcie
```

Próba dzielenia przez zero przenosi wykonanie do odpowiedniego `except`. `else` jest pominięte, lecz `finally` zostaje wykonane.

### Pytanie 5

```text
7
```

Zamieniamy `"4"` i `"3"`, a element `"x"` pomijamy. Suma to `4 + 3`.

### Pytanie 6

```text
Ujemna
```

Funkcja zgłasza `ValueError` przed instrukcją `return`. `print(sprawdz(-2))` nie otrzymuje wyniku do wyświetlenia, ale `except` drukuje opis wyjątku.

---

## 24. Słowniczek najważniejszych pojęć

| Pojęcie | Proste wyjaśnienie |
|---|---|
| Błąd składni | Kod zapisany w sposób, którego Python nie potrafi poprawnie odczytać |
| Wyjątek | Sygnał o problemie, który wystąpił podczas wykonywania programu |
| Traceback | Informacja o drodze wykonywania do miejsca wystąpienia problemu |
| Debugowanie | Odszukiwanie i poprawianie przyczyn nieprawidłowego działania |
| `try` | Blok, w którym próbujemy wykonać operację |
| `except` | Blok obsługujący wskazany wyjątek |
| `else` przy `try` | Blok wykonywany, gdy w `try` nie było wyjątku |
| `finally` | Blok wykonywany przy opuszczaniu konstrukcji `try` |
| `raise` | Polecenie zgłaszające wyjątek |
| `ValueError` | Niepoprawna postać lub wartość danych |
| `ZeroDivisionError` | Próba dzielenia przez zero |
| `FileNotFoundError` | Wskazany plik nie istnieje w oczekiwanym miejscu |
| `json.JSONDecodeError` | Tekst nie jest poprawnie zapisanym JSON-em |
| `breakpoint` | Miejsce, w którym debugger zatrzymuje program |

---

## 25. Podsumowanie lekcji

Po tej lekcji potrafisz nie tylko napisać program, ale również **sprawdzić, co się stanie, gdy coś pójdzie niezgodnie z planem**.

**Najważniejsze rzeczy do zapamiętania:**

1. `SyntaxError` oznacza problem z zapisem kodu, a nie błąd wpisanej liczby.
2. Traceback pokazuje rodzaj błędu i ścieżkę do miejsca jego wystąpienia.
3. `try` wykonuje ryzykowną operację; `except` obsługuje znany wyjątek.
4. Przechwytuj konkretne wyjątki — nie ukrywaj wszystkich problemów.
5. `else` po `try` oznacza, że próba nie zgłosiła wyjątku.
6. `finally` zwykle służy do porządkowania po operacji.
7. `raise` umożliwia zgłoszenie błędu, gdy np. ocena jest poza zakresem.
8. Warto najpierw sprawdzić dane przez `if`, jeśli jest to proste i wystarczające.
9. Jeśli JSON jest uszkodzony, nie zastępuj go automatycznie pustą zawartością.
10. Debugowanie to szukanie **przyczyny**, nie tylko wyświetlanie komunikatu.

### Mały sprawdzian praktyczny

Bez zaglądania do rozwiązań napisz krótki program, który: pobierze liczbę `float`, sprawdzi, czy nie jest ujemna, a następnie wypisze jej pierwiastek za pomocą `math.sqrt()`. Niepoprawny tekst i ujemna liczba muszą wywołać czytelny komunikat.

Jeśli samodzielnie potrafisz uzasadnić, kiedy zastosować `if`, a kiedy `try/except`, opanowałeś najważniejsze umiejętności z tej lekcji.

---

## 26. Co dalej? — Lekcja 11

W kolejnej lekcji zajmiemy się **organizowaniem większych programów: własnymi modułami, dzieleniem kodu na pliki i podstawami testowania funkcji**. Wykorzystamy znane już słowniki, JSON i obsługę błędów, aby programy były łatwiejsze do rozwijania.

---

*Materiał szkoleniowy — Python od zera, lekcja 10. Pliki `.py`, dane testowe oraz README znajdują się w dołączonym archiwum ZIP.*
