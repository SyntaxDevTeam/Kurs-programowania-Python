# Python od zera — Lekcja 4

**Poziom:** szkoła średnia, nauka od podstaw  
**Temat:** napisy (`str`) i listy (`list`) — przechowywanie, odczytywanie i zmienianie danych  
**Czas:** około 70–100 minut (z ćwiczeniami)  
**Potrzebujesz:** Pythona 3 i edytora, np. Thonny lub Visual Studio Code.

> **Jak korzystać z lekcji?** Czytaj po kolei, a każdy program przepisz do osobnego pliku `.py` i uruchom. Następnie zmień jedną rzecz i sprawdź, co się stanie. Zadania spróbuj wykonać samodzielnie — rozwiązania znajdziesz na końcu. Nie musisz znać żadnego innego języka programowania.

## Czego nauczysz się w tej lekcji?

Po ukończeniu lekcji będziesz umieć:

- rozpoznać, czym jest napis (`str`) i lista (`list`);
- odczytywać znaki i elementy przy użyciu **indeksów**;
- wybierać fragmenty tekstu i list za pomocą **wycinków**;
- sprawdzać długość danych funkcją `len()`;
- przekształcać tekst za pomocą `lower()`, `upper()`, `strip()` i `replace()`;
- sprawdzać, czy tekst lub element występuje w danych;
- dodawać, usuwać i zmieniać elementy list;
- przetwarzać napisy i listy w pętlach `for`;
- napisać program tworzący **odwrotną sekwencję komplementarną DNA**;
- samodzielnie rozwiązywać zadania łączące materiał z czterech lekcji.

---

## 1. Powtórka: zmienna i pętla

Pamiętasz takie polecenia?

```python
imie = "Ola"
print(imie)

for liczba in range(1, 4):
    print(liczba)
```

**Wynik:**

```text
Ola
1
2
3
```

Do tej pory zmienna często przechowywała pojedynczą liczbę albo tekst. Dzisiaj nauczymy się **zaglądać do wnętrza tekstu** oraz przechowywać **wiele wartości w jednej liście**.

---

## 2. Czym jest napis (`str`)?

Napis to tekst złożony z **znaków**. Znakiem może być litera, cyfra, spacja albo znak interpunkcyjny.

```python
imie = "Kasia"
miasto = 'Kraków'
zdanie = "Mam 16 lat."

print(imie)
print(miasto)
print(zdanie)
```

Napisy zapisujemy między cudzysłowami `"..."` albo apostrofami `'...'`. Oba sposoby są poprawne.

**Zapamiętaj:** napis `"123"` jest tekstem, a liczba `123` jest liczbą. To nie to samo.

```python
print("12" + "3")  # 123 — łączenie tekstów
print(12 + 3)      # 15 — dodawanie liczb
```

### Łączenie napisów

```python
imie = "Jan"
przywitanie = "Cześć, " + imie + "!"

print(przywitanie)
```

**Wynik:** `Cześć, Jan!`

Poznasz też wygodny sposób z wcześniejszych lekcji — tzw. *f-string*:

```python
imie = "Jan"
wiek = 17

print(f"{imie} ma {wiek} lat.")
```

**Wynik:** `Jan ma 17 lat.`

---

## 3. Indeksy — czyli numerowanie znaków

Każdy znak napisu ma swoje miejsce, nazywane **indeksem**. W Pythonie liczenie zaczyna się od **zera**, nie od jedynki.

Spójrz na napis `KOTY`:

| Znak | K | O | T | Y |
|---|---|---|---|---|
| Indeks od początku | 0 | 1 | 2 | 3 |
| Indeks od końca | -4 | -3 | -2 | -1 |

Zapis `napis[indeks]` oznacza: „pobierz znak z podanego miejsca”.

```python
slowo = "KOTY"

print(slowo[0])   # K
print(slowo[1])   # O
print(slowo[3])   # Y
print(slowo[-1])  # Y
```

### Wyjaśnienie linijka po linijce

1. `slowo = "KOTY"` zapisuje cztery znaki w zmiennej.
2. `slowo[0]` oznacza pierwszy znak, czyli `K`.
3. `slowo[1]` oznacza drugi znak, czyli `O`.
4. `slowo[-1]` oznacza ostatni znak, czyli `Y`.

Indeksy ujemne pozwalają liczyć od końca. `-1` to ostatni element, `-2` to przedostatni.

### Typowy błąd: indeks poza zakresem

Napis `"KOTY"` ma cztery znaki, ale ich indeksy wynoszą od `0` do `3`. Gdy spróbujesz pobrać `slowo[4]`, Python zgłosi błąd `IndexError`.

Nie uruchamiaj takiej linijki jako części poprawnego programu:

```python
slowo = "KOTY"
# print(slowo[4])  # IndexError — nie ma znaku o indeksie 4
```

**Minićwiczenie:** Co pokaże `print("SZKOŁA"[2])`? Spróbuj odpowiedzieć, zanim uruchomisz kod. Odpowiedź: `K`.

---

## 4. `len()` — długość napisu

`len()` mówi, ile elementów znajduje się w napisie lub liście. W napisie liczy znaki — **również spacje**.

```python
tekst = "Ala ma kota"

print(len(tekst))
```

**Wynik:** `11`.

Dlaczego? `Ala` to 3 znaki, spacje to 2 znaki, `ma` to 2 znaki, `kota` to 4 znaki. Razem: 3 + 2 + 2 + 4 = 11.

### Pierwsza i ostatnia litera

```python
slowo = "Python"

print(slowo[0])       # P
print(slowo[-1])      # n
print(len(slowo))     # 6
```

**Uwaga na pusty napis:** `""` ma długość zero i nie ma pierwszego znaku. W prawdziwym programie warto to sprawdzić.

```python
tekst = input("Wpisz coś: ")

if len(tekst) > 0:
    print("Pierwszy znak:", tekst[0])
else:
    print("Nic nie wpisano.")
```

---

## 5. Wycinki — pobieranie fragmentu tekstu

Czasami chcemy pobrać więcej niż jeden znak. Wtedy używamy zapisu:

`napis[start:koniec]`

`start` jest uwzględniany, natomiast `koniec` — **nie**. To bardzo ważna zasada.

```python
tekst = "PROGRAM"

print(tekst[0:3])  # PRO
print(tekst[3:7])  # GRAM
print(tekst[:4])   # PROG
print(tekst[4:])   # RAM
```

### Czytanie wycinków

- `tekst[0:3]` — znaki o indeksach 0, 1 i 2.
- `tekst[:4]` — od początku do indeksu 3.
- `tekst[4:]` — od indeksu 4 do końca.
- `tekst[:]` — cały napis.

Można też podać **krok**, czyli odległość między kolejnymi znakami:

```python
tekst = "ABCDEFG"

print(tekst[::2])   # ACEG
print(tekst[::-1])  # GFEDCBA
```

`[::2]` wybiera co drugi znak, a `[::-1]` czyta tekst od końca do początku. To drugie wykorzystamy w projekcie DNA.

### Ćwiczenie na kartce

Dla `napis = "KOMPUTER"` spróbuj przewidzieć wyniki:

| Wyrażenie | Wynik |
|---|---|
| `napis[0:3]` | `KOM` |
| `napis[3:]` | `PUTER` |
| `napis[-2:]` | `ER` |
| `napis[::-1]` | `RETUPMOK` |

---

## 6. Zmiana wyglądu tekstu — przydatne metody

**Metoda** to polecenie, które zapisujemy po nazwie zmiennej lub wartości, po kropce, np. `tekst.upper()`.

Na razie wystarczy rozumieć, co taka metoda robi. Własne funkcje napiszemy w lekcji 5.

### `upper()` i `lower()` — wielkie i małe litery

```python
tekst = "PyThOn"

print(tekst.upper())  # PYTHON
print(tekst.lower())  # python
```

To przydaje się np. do porównania odpowiedzi `TAK`, `Tak` i `tak`.

```python
odpowiedz = input("Czy chcesz kontynuować? (tak/nie): ")

if odpowiedz.lower() == "tak":
    print("Kontynuujemy!")
else:
    print("Nie wybrano odpowiedzi tak.")
```

### `strip()` — usuwa spacje z brzegów

```python
nazwa = "   Ania   "

print(nazwa.strip())  # Ania
```

`strip()` usuwa białe znaki z początku i końca napisu, a nie spacje w środku zdania.

### `replace()` — zamiana fragmentu

```python
zdanie = "Lubię koty"

print(zdanie.replace("koty", "psy"))
```

**Wynik:** `Lubię psy`

### `count()` — ile razy występuje fragment?

```python
tekst = "banan"

print(tekst.count("a"))  # 2
print(tekst.count("na")) # 1
```

### `find()` — gdzie zaczyna się szukany tekst?

```python
zdanie = "Ala lubi gruszki"

print(zdanie.find("lubi"))  # 4
print(zdanie.find("kot"))   # -1
```

Gdy fragmentu nie ma w tekście, `find()` zwraca `-1`.

### Kilka metod po kolei

```python
odpowiedz = "   TaK   "

print(odpowiedz.strip().lower())  # tak
```

Najpierw usuwamy zbędne spacje, później zamieniamy litery na małe.

---

## 7. `in` — sprawdzanie, czy coś występuje

Słowo `in` pozwala sprawdzić, czy w tekście znajduje się znak lub fragment zdania.

```python
zdanie = "Lubię programowanie"

print("program" in zdanie)  # True
print("pies" in zdanie)     # False
```

Wynik jest typu `bool` — czyli `True` (prawda) albo `False` (fałsz).

W połączeniu z `if` można tworzyć praktyczne programy:

```python
email = input("Podaj adres e-mail: ")

if "@" in email:
    print("Adres zawiera znak @.")
else:
    print("Brakuje znaku @.")
```

**Ważne:** sprawdzenie obecności `@` nie oznacza jeszcze pełnej poprawności adresu e-mail. To tylko prosta demonstracja.

---

## 8. Napisy i pętla `for`

Pętla `for` potrafi przechodzić **po kolejnych znakach tekstu** — bez używania `range()`.

```python
slowo = "KOT"

for litera in slowo:
    print(litera)
```

**Wynik:**

```text
K
O
T
```

### Licznik samogłosek

Stwórzmy program liczący samogłoski w tekście.

```python
tekst = input("Wpisz słowo lub zdanie: ").lower()
samogloski = "aeiouyąęó"
licznik = 0

for litera in tekst:
    if litera in samogloski:
        licznik = licznik + 1

print("Liczba samogłosek:", licznik)
```

**Przykład:** dla słowa `kot` wynik wynosi `1`, ponieważ występuje w nim samogłoska `o`.

**Krok po kroku:**

1. `input()` pobiera tekst.
2. `.lower()` zamienia wielkie litery na małe, dzięki czemu `A` będzie liczone tak samo jak `a`.
3. `samogloski` to napis zawierający znaki, które chcemy zliczać.
4. `for` przechodzi po każdej literze.
5. `if litera in samogloski` sprawdza, czy bieżąca litera jest samogłoską.
6. Jeśli tak, zwiększamy `licznik` o 1.
7. Po zakończeniu pętli pokazujemy wynik.

**Dodatkowa próba:** zamień `samogloski` na `"aeiouy"` i sprawdź, co zmieni się dla polskich słów.

---

## 9. Ważna cecha napisów: nie zmieniamy pojedynczego znaku

Załóżmy, że mamy napis `kot` i chcemy zamienić literę `k` na `p`.

Nie można wykonać takiej przypisanej zmiany:

```python
slowo = "kot"
# slowo[0] = "p"  # TypeError — napisy są niemodyfikowalne
```

Mówimy, że napisy są **niemodyfikowalne** (*immutable*): po utworzeniu napisu nie da się podmienić pojedynczego znaku wewnątrz niego.

Możemy jednak utworzyć **nowy napis** i zapisać go w tej samej zmiennej:

```python
slowo = "kot"
slowo = "p" + slowo[1:]

print(slowo)  # pot
```

Metody takie jak `replace()` również zwracają **nowy tekst**:

```python
slowo = "kot"
nowe_slowo = slowo.replace("k", "p")

print(slowo)       # kot
print(nowe_slowo)  # pot
```

To ważna różnica w porównaniu z listami, które poznasz za chwilę.

---

## 10. Lista (`list`) — wiele wartości w jednej zmiennej

Wyobraź sobie listę zakupów. Zamiast tworzyć osobną zmienną dla każdego produktu, możemy przechowywać je razem:

```python
zakupy = ["chleb", "mleko", "jajka"]

print(zakupy)
```

**Wynik:**

```text
['chleb', 'mleko', 'jajka']
```

**Lista** jest uporządkowanym zbiorem elementów. Elementy zapisujemy w nawiasach kwadratowych `[]`, rozdzielając je przecinkami.

Lista może zawierać napisy, liczby, a nawet różne typy jednocześnie:

```python
oceny = [5, 4, 3, 5]
kolory = ["czerwony", "zielony", "niebieski"]
rozne = ["Ala", 16, True]

print(oceny)
print(kolory)
print(rozne)
```

Dla początkujących najłatwiej pracować z listami, których elementy są podobne — np. same liczby albo same nazwy produktów.

### Pusta lista

```python
zadania = []
print(zadania)
```

**Wynik:** `[]`.

---

## 11. Odczytywanie elementów listy

Tak samo jak przy napisach, elementy listy mają indeksy zaczynające się od zera:

```python
owoce = ["jabłko", "banan", "gruszka"]

print(owoce[0])   # jabłko
print(owoce[1])   # banan
print(owoce[-1])  # gruszka
print(len(owoce)) # 3
```

| Indeks | Element |
|---|---|
| `0` | `"jabłko"` |
| `1` | `"banan"` |
| `2` | `"gruszka"` |
| `-1` | `"gruszka"` |

### Wycinki list

Wycinki mają takie same zasady jak w tekstach:

```python
liczby = [10, 20, 30, 40, 50]

print(liczby[1:4])  # [20, 30, 40]
print(liczby[:2])   # [10, 20]
print(liczby[-2:])  # [40, 50]
print(liczby[::-1]) # [50, 40, 30, 20, 10]
```

**Uwaga:** wycinek `liczby[1:4]` tworzy nową listę z wybranymi elementami.

---

## 12. Zmienianie zawartości listy

W przeciwieństwie do napisów, **listy można modyfikować**.

```python
owoce = ["jabłko", "banan", "gruszka"]

owoce[1] = "śliwka"

print(owoce)
```

**Wynik:**

```text
['jabłko', 'śliwka', 'gruszka']
```

Linijka `owoce[1] = "śliwka"` zastępuje drugi element listy.

### `append()` — dodawanie na końcu

```python
zakupy = ["chleb", "mleko"]
zakupy.append("ser")

print(zakupy)  # ['chleb', 'mleko', 'ser']
```

### `insert()` — dodawanie w wybranym miejscu

```python
zakupy = ["chleb", "ser"]
zakupy.insert(1, "mleko")

print(zakupy)  # ['chleb', 'mleko', 'ser']
```

`insert(1, "mleko")` wstawia nowy element na indeksie `1`, przesuwając następne elementy w prawo.

### `remove()` — usuwanie po wartości

```python
zakupy = ["chleb", "mleko", "ser"]
zakupy.remove("mleko")

print(zakupy)  # ['chleb', 'ser']
```

Jeśli podanej wartości nie ma na liście, `remove()` zgłosi błąd `ValueError`. Można się przed nim zabezpieczyć:

```python
zakupy = ["chleb", "mleko"]

if "ser" in zakupy:
    zakupy.remove("ser")
else:
    print("Nie ma sera na liście.")
```

Jeżeli dana wartość występuje kilka razy, `remove()` usuwa tylko jej **pierwsze wystąpienie**.

### `pop()` — usuwanie po indeksie

```python
liczby = [10, 20, 30]
usunieta = liczby.pop(1)

print(usunieta)  # 20
print(liczby)    # [10, 30]
```

`pop()` usuwa element i **zwraca jego wartość**. Bez indeksu usuwa ostatni element listy. Z pustej listy nie można wykonać `pop()` — powstanie `IndexError`.

### Ściąga: operacje na listach

| Zapis | Działanie |
|---|---|
| `lista.append(x)` | Dodaje `x` na koniec. |
| `lista.insert(i, x)` | Wstawia `x` na indeksie `i`. |
| `lista.remove(x)` | Usuwa pierwsze wystąpienie `x`. |
| `lista.pop(i)` | Usuwa i zwraca element o indeksie `i`. |
| `lista[i] = x` | Zastępuje element o indeksie `i`. |
| `len(lista)` | Zwraca liczbę elementów. |
| `x in lista` | Sprawdza, czy element występuje na liście. |

---

## 13. Pętla `for` i listy

W lekcji 3 używaliśmy pętli `for` z `range()`. Teraz można zrobić coś jeszcze prostszego — przejść po kolejnych elementach listy.

```python
owoce = ["jabłko", "banan", "gruszka"]

for owoc in owoce:
    print("Lubię", owoc)
```

**Wynik:**

```text
Lubię jabłko
Lubię banan
Lubię gruszka
```

### Suma elementów listy

```python
punkty = [5, 10, 8, 7]
suma = 0

for punkt in punkty:
    suma = suma + punkt

print("Razem:", suma)
```

**Wynik:** `Razem: 30`.

Pętla pobiera po kolei wartości `5`, `10`, `8`, `7`, a zmienna `suma` rośnie.

| Kolejny punkt | Suma po dodaniu |
|---:|---:|
| 5 | 5 |
| 10 | 15 |
| 8 | 23 |
| 7 | 30 |

### Znajdowanie największej liczby

Python ma gotową funkcję `max()`, ale warto najpierw zrozumieć, jak można to zrobić samodzielnie.

```python
liczby = [12, 7, 25, 9]
najwieksza = liczby[0]

for liczba in liczby:
    if liczba > najwieksza:
        najwieksza = liczba

print("Największa:", najwieksza)
```

**Wynik:** `Największa: 25`.

Zmienna `najwieksza` na początku przechowuje pierwszą wartość z listy. Każda następna liczba jest z nią porównywana. Takie rozwiązanie zakłada, że lista nie jest pusta.

---

## 14. Porządkowanie list

Czasami kolejność elementów ma znaczenie.

```python
oceny = [5, 2, 4, 3]

oceny.sort()
print(oceny)  # [2, 3, 4, 5]
```

Metoda `sort()` **zmienia istniejącą listę**. Liczby zostały ustawione rosnąco.

```python
liczby = [10, 2, 8]

liczby.sort(reverse=True)
print(liczby)  # [10, 8, 2]
```

Argument `reverse=True` odwraca kolejność sortowania.

Jeżeli nie chcesz zmieniać oryginalnej listy, użyj `sorted()`:

```python
liczby = [10, 2, 8]
posortowane = sorted(liczby)

print(liczby)      # [10, 2, 8]
print(posortowane)  # [2, 8, 10]
```

**Częsty błąd:** `sort()` nie zwraca posortowanej listy. Zwraca `None`, bo jego zadaniem jest zmiana listy w miejscu. Nie zapisuj więc `wynik = liczby.sort()` z zamiarem otrzymania nowej listy.

---

## 15. Pierwszy program praktyczny — lista zakupów

Zbudujemy program, do którego użytkownik dopisuje produkty. Wpisanie `koniec` zatrzyma zbieranie danych.

```python
zakupy = []

print("Lista zakupów")
print("Wpisz nazwę produktu lub 'koniec'.")

while True:
    produkt = input("Produkt: ").strip()

    if produkt.lower() == "koniec":
        break

    if produkt == "":
        print("Wpisz nazwę produktu.")
        continue

    zakupy.append(produkt)

print("\nTwoje zakupy:")

if len(zakupy) == 0:
    print("Lista jest pusta.")
else:
    for produkt in zakupy:
        print("-", produkt)
```

**Przykładowe uruchomienie:**

```text
Lista zakupów
Wpisz nazwę produktu lub 'koniec'.
Produkt: Chleb
Produkt: Mleko
Produkt: koniec

Twoje zakupy:
- Chleb
- Mleko
```

### Co trzeba zrozumieć?

1. `zakupy = []` tworzy pustą listę.
2. `while True` powtarza pytanie, dopóki nie użyjemy `break`.
3. `strip()` usuwa zbędne spacje wokół odpowiedzi.
4. `produkt.lower() == "koniec"` rozpoznaje również `KONIEC` lub `Koniec`.
5. Puste odpowiedzi pomijamy dzięki `continue`.
6. `append()` dopisuje produkt do listy.
7. Po zakończeniu `for` wyświetla zapisane produkty.

**Eksperyment:** dodaj trzy produkty i sprawdź, co się stanie, jeśli wpiszesz `KONIEC` wielkimi literami.

---

## 16. Projekt główny — odwrotna sekwencja komplementarna DNA

To zadanie łączy programowanie z biologią. Nie potrzebujemy żadnej dodatkowej biblioteki.

### A. Czym są litery DNA?

Sekwencja DNA jest zapisywana za pomocą czterech liter:

| Litera | Nazwa zasady | Łączy się z |
|---|---|---|
| `A` | adenina | `T` |
| `T` | tymina | `A` |
| `C` | cytozyna | `G` |
| `G` | guanina | `C` |

W uproszczeniu: jeśli w jednej nici jest `A`, w nici komplementarnej odpowiada jej `T`. Analogicznie `C` odpowiada `G`.

### B. Sekwencja komplementarna a odwrotna sekwencja komplementarna

Weźmy przykład:

```text
Sekwencja wejściowa:       AATTGG
Sekwencja komplementarna:  TTAACC
Odwrotna komplementarna:   CCAATT
```

W zadaniu wykonujemy **dwie czynności**:

1. Zamieniamy każdą literę na pasującą do niej literę.
2. Odczytujemy otrzymaną sekwencję od końca.

To właśnie oznacza *odwrotna sekwencja komplementarna* (*reverse complement*).

### C. Najpierw rozwiążmy prostszy problem: odwróć napis

```python
sekwencja = "AATTGG"

print(sekwencja[::-1])
```

**Wynik:** `GGTTAA`.

Przypomnienie: `[::-1]` pozwala odczytać znaki od końca.

### D. Teraz utwórz sekwencję komplementarną

```python
sekwencja = "AATTGG"
komplementarna = ""

for litera in sekwencja:
    if litera == "A":
        komplementarna = komplementarna + "T"
    elif litera == "T":
        komplementarna = komplementarna + "A"
    elif litera == "C":
        komplementarna = komplementarna + "G"
    elif litera == "G":
        komplementarna = komplementarna + "C"

print(komplementarna)
```

**Wynik:** `TTAACC`.

### E. Kompletny program z kontrolą błędów

Poniższy program sprawdza, czy użytkownik wpisał tylko litery `A`, `T`, `C`, `G`. Nie przyjmuje pustej sekwencji.

```python
print("=== Odwrotna sekwencja komplementarna DNA ===")

sekwencja = input("Podaj sekwencję DNA: ").strip().upper()
komplementarna = ""
poprawna = True

if sekwencja == "":
    poprawna = False
else:
    for litera in sekwencja:
        if litera == "A":
            komplementarna = komplementarna + "T"
        elif litera == "T":
            komplementarna = komplementarna + "A"
        elif litera == "C":
            komplementarna = komplementarna + "G"
        elif litera == "G":
            komplementarna = komplementarna + "C"
        else:
            poprawna = False
            break

if poprawna:
    odwrotna = komplementarna[::-1]
    print("Sekwencja wejściowa:", sekwencja)
    print("Komplementarna:", komplementarna)
    print("Odwrotna komplementarna:", odwrotna)
else:
    print("Błąd: wpisz co najmniej jedną literę A, T, C lub G.")
```

### F. Prześledźmy program krok po kroku

1. `input()` pobiera tekst, `strip()` usuwa spacje na brzegach, a `upper()` zamienia litery na wielkie.
2. `komplementarna = ""` tworzy pusty napis, do którego będą dopisywane litery.
3. `poprawna = True` oznacza, że **na razie** zakładamy poprawność danych.
4. Pusty napis od razu uznajemy za niepoprawny.
5. Pętla `for` analizuje każdą literę.
6. `if` i `elif` wybierają właściwą literę komplementarną.
7. Jeśli natrafimy na niedozwolony znak, ustawiamy `poprawna = False` i kończymy pętlę za pomocą `break`.
8. Jeśli wszystkie znaki były poprawne, `komplementarna[::-1]` odwraca kolejność znaków.
9. Wyświetlamy wynik lub informację o błędzie.

### G. Przykładowe uruchomienia

**Przykład 1 — poprawne dane:**

```text
Podaj sekwencję DNA: aattgg
Sekwencja wejściowa: AATTGG
Komplementarna: TTAACC
Odwrotna komplementarna: CCAATT
```

**Przykład 2 — inna sekwencja:**

```text
Podaj sekwencję DNA: ATCG
Sekwencja wejściowa: ATCG
Komplementarna: TAGC
Odwrotna komplementarna: CGAT
```

**Przykład 3 — błędne dane:**

```text
Podaj sekwencję DNA: ATXG
Błąd: wpisz co najmniej jedną literę A, T, C lub G.
```

### H. Dlaczego to zadanie jest ważne?

W jednym programie wykorzystaliśmy umiejętności poznane od pierwszej lekcji:

- zmienne i napisy;
- `input()` i `print()`;
- warunki `if`, `elif`, `else`;
- pętlę `for` i polecenie `break`;
- metody `strip()` i `upper()`;
- wycinek `[::-1]`;
- sprawdzanie poprawności danych.

**Uwaga biologiczna:** to ćwiczenie dotyczy prostych sekwencji DNA zapisanych tylko jako `A`, `T`, `C`, `G`. W rzeczywistych danych biologicznych mogą występować także symbole oznaczające niejednoznaczne nukleotydy, ale nie uwzględniamy ich na tym etapie kursu.

---

## 17. Typowe błędy początkujących

### Błąd 1 — pomylony indeks

```python
litery = ["A", "B", "C"]

print(litery[0])  # A — pierwszy element
# print(litery[3])  # IndexError — brak czwartego elementu
```

Indeks ostatniego elementu wynosi `len(lista) - 1` — o ile lista nie jest pusta.

### Błąd 2 — mylenie napisu z listą

```python
napis = "ABC"
lista = ["A", "B", "C"]

print(napis[0])  # A
print(lista[0])  # A
print(napis)     # ABC
print(lista)     # ['A', 'B', 'C']
```

Mimo że można odczytać pierwszy znak/element podobnie, to są **różne typy danych**.

### Błąd 3 — wywołanie `remove()` dla nieistniejącej wartości

```python
lista = ["mleko", "chleb"]

if "ser" in lista:
    lista.remove("ser")
else:
    print("Nie znaleziono produktu.")
```

### Błąd 4 — brak przypisania wyniku metody tekstowej

```python
slowo = "kot"
slowo.upper()  # samo wywołanie nie zmienia zmiennej
print(slowo)   # kot

slowo = slowo.upper()
print(slowo)   # KOT
```

### Błąd 5 — oczekiwanie nowej listy z `sort()`

```python
liczby = [3, 1, 2]
liczby.sort()

print(liczby)  # [1, 2, 3]
```

Jeśli potrzebujesz nowej listy, użyj `posortowane = sorted(liczby)`.

### Błąd 6 — nieodwrócona sekwencja DNA

Wynik `TTAACC` dla wejścia `AATTGG` to tylko **komplementarna** sekwencja. Wynikiem zadania na **odwrotną komplementarną** jest `CCAATT`.

---

## 18. Zadania do samodzielnego wykonania

**Zasada:** nie zaglądaj od razu do rozwiązań. Najpierw napisz własny kod i sprawdź kilka przykładów.

### Zadanie 1 — Pierwszy i ostatni znak (łatwe)

Poproś użytkownika o słowo. Wyświetl liczbę znaków, pierwszy i ostatni znak. Jeśli użytkownik nie wpisze niczego, pokaż czytelny komunikat.

**Przykład:** dla `szkoła` wynik to długość `6`, pierwszy znak `s`, ostatni `a`.

### Zadanie 2 — Tekst bez spacji (łatwe)

Pobierz tekst. Usuń spacje **na początku i końcu** oraz zamień wszystkie litery na małe.

**Przykład:** `"  HeLLo  "` → `"hello"`.

### Zadanie 3 — Licznik liter (średnie)

Wczytaj tekst i policz, ile razy pojawia się w nim litera `a` — bez względu na wielkość litery.

**Przykład:** `"Ala ma kota"` → `4`.

### Zadanie 4 — Lista zakupów (średnie)

Utwórz listę z trzema produktami. Dopisz czwarty produkt, usuń wybrany produkt, a potem wyświetl wszystkie pozostałe produkty w pętli `for`.

### Zadanie 5 — Średnia ocen (średnie)

Masz listę `oceny = [5, 4, 3, 5, 4]`. Policz sumę ocen, a następnie ich średnią. Nie musisz jeszcze znać własnych funkcji — wystarczą pętla, zmienne i `len()`.

**Oczekiwany wynik:** `4.2`.

### Zadanie 6 — Największa liczba (średnie)

Dla listy `[8, 19, 3, 27, 14]` znajdź największą wartość przy użyciu pętli `for` i `if`. Na razie **nie korzystaj** z gotowej funkcji `max()`.

### Zadanie 7 — Palindrom (trudniejsze)

Sprawdź, czy podane słowo czyta się tak samo od lewej do prawej i od prawej do lewej. Na potrzeby tego zadania zakładamy, że użytkownik wpisuje jedno słowo bez spacji.

**Przykłady:** `kajak` → tak; `python` → nie. Wielkość liter nie powinna mieć znaczenia.

### Zadanie 8 — DNA (trudniejsze)

Samodzielnie napisz program, który dla podanej sekwencji DNA:

1. Sprawdza, czy składa się wyłącznie z liter `A`, `T`, `C`, `G` i nie jest pusta.
2. Tworzy sekwencję komplementarną.
3. Odwraca wynik.
4. Wyświetla oba wyniki.

Sprawdź swój program dla `AATTGG`, `ATCG`, `GGGG`, `ATX` oraz pustego wejścia.

### Zadanie dodatkowe — Menu listy zakupów (dla ambitnych)

Rozbuduj program tak, by użytkownik mógł wybierać operacje:

```text
1 - Dodaj produkt
2 - Usuń produkt
3 - Pokaż listę
4 - Zakończ
```

Program powinien działać w pętli `while`, aż użytkownik wybierze `4`. Usuwaj produkt tylko wtedy, gdy faktycznie znajduje się na liście.

---

## 19. Rozwiązania zadań — otwórz dopiero po własnej próbie

### Rozwiązanie zadania 1

```python
slowo = input("Podaj słowo: ")

if len(slowo) == 0:
    print("Nie wpisano żadnego znaku.")
else:
    print("Długość:", len(slowo))
    print("Pierwszy znak:", slowo[0])
    print("Ostatni znak:", slowo[-1])
```

**Dlaczego działa?** Sprawdzamy pusty napis, zanim spróbujemy odczytać jego znaki. Dzięki temu unikamy błędu `IndexError`.

### Rozwiązanie zadania 2

```python
tekst = input("Podaj tekst: ")
wynik = tekst.strip().lower()

print(wynik)
```

**Dlaczego działa?** `strip()` usuwa białe znaki z brzegów, a `lower()` zamienia wielkie litery na małe.

### Rozwiązanie zadania 3

```python
tekst = input("Podaj tekst: ").lower()
licznik = 0

for litera in tekst:
    if litera == "a":
        licznik = licznik + 1

print("Liczba liter a:", licznik)
```

Można też skorzystać z poznanej metody `tekst.count("a")`.

### Rozwiązanie zadania 4

```python
zakupy = ["chleb", "mleko", "jajka"]

zakupy.append("ser")
zakupy.remove("mleko")

for produkt in zakupy:
    print("-", produkt)
```

**Wynik:** chleb, jajka, ser — każdy produkt w osobnej linii.

### Rozwiązanie zadania 5

```python
oceny = [5, 4, 3, 5, 4]
suma = 0

for ocena in oceny:
    suma = suma + ocena

srednia = suma / len(oceny)

print("Suma:", suma)
print("Średnia:", srednia)
```

**Wynik:** suma `21`, średnia `4.2`. Dzielimy sumę przez liczbę ocen, czyli `5`.

### Rozwiązanie zadania 6

```python
liczby = [8, 19, 3, 27, 14]
najwieksza = liczby[0]

for liczba in liczby:
    if liczba > najwieksza:
        najwieksza = liczba

print("Największa liczba:", najwieksza)
```

**Wynik:** `27`. Zmienna `najwieksza` przechowuje największą liczbę spośród sprawdzonych dotąd elementów.

### Rozwiązanie zadania 7

```python
slowo = input("Podaj słowo: ").lower()

if slowo == slowo[::-1]:
    print("To palindrom.")
else:
    print("To nie jest palindrom.")
```

**Dlaczego działa?** Porównujemy słowo z nim samym, ale odwróconym. Ponieważ używamy `lower()`, `Kajak` i `kajak` są traktowane tak samo. Zadanie dotyczy pojedynczego słowa, a nie całych zdań.

### Rozwiązanie zadania 8

```python
sekwencja = input("Podaj DNA: ").strip().upper()
komplementarna = ""
poprawna = True

if sekwencja == "":
    poprawna = False
else:
    for litera in sekwencja:
        if litera == "A":
            komplementarna += "T"
        elif litera == "T":
            komplementarna += "A"
        elif litera == "C":
            komplementarna += "G"
        elif litera == "G":
            komplementarna += "C"
        else:
            poprawna = False
            break

if poprawna:
    print("Komplementarna:", komplementarna)
    print("Odwrotna komplementarna:", komplementarna[::-1])
else:
    print("Niepoprawna sekwencja DNA.")
```

**Nowy, krótki zapis:** `komplementarna += "T"` znaczy to samo co `komplementarna = komplementarna + "T"`. Dla początkujących oba zapisy są poprawne.

**Wyniki kontrolne:**

| Wejście | Komplementarna | Odwrotna komplementarna |
|---|---|---|
| `AATTGG` | `TTAACC` | `CCAATT` |
| `ATCG` | `TAGC` | `CGAT` |
| `GGGG` | `CCCC` | `CCCC` |
| `ATX` | błąd | błąd |
| pusty tekst | błąd | błąd |

### Rozwiązanie zadania dodatkowego

```python
zakupy = []

while True:
    print("\n1 - Dodaj produkt")
    print("2 - Usuń produkt")
    print("3 - Pokaż listę")
    print("4 - Zakończ")

    wybor = input("Twój wybór: ").strip()

    if wybor == "1":
        produkt = input("Co dodać? ").strip()
        if produkt != "":
            zakupy.append(produkt)
            print("Dodano produkt.")
        else:
            print("Nazwa nie może być pusta.")
    elif wybor == "2":
        produkt = input("Co usunąć? ").strip()
        if produkt in zakupy:
            zakupy.remove(produkt)
            print("Usunięto produkt.")
        else:
            print("Nie ma takiego produktu.")
    elif wybor == "3":
        if len(zakupy) == 0:
            print("Lista jest pusta.")
        else:
            for produkt in zakupy:
                print("-", produkt)
    elif wybor == "4":
        print("Do zobaczenia!")
        break
    else:
        print("Wybierz liczbę od 1 do 4.")
```

**Ważne:** jeżeli produkt występuje na liście kilka razy, `remove()` usuwa tylko pierwszą pasującą pozycję. To normalne zachowanie tej metody.

---

## 20. Sprawdź, co zapamiętałeś

Spróbuj przewidzieć wyniki **bez uruchamiania kodu**.

**Pytanie 1**

```python
print("KOT"[1])
```

**Pytanie 2**

```python
print("Python"[-1])
```

**Pytanie 3**

```python
print("ABCDE"[1:4])
```

**Pytanie 4**

```python
print("Dom"[::-1])
```

**Pytanie 5**

```python
lista = [10, 20, 30]
lista.append(40)
print(len(lista))
```

**Pytanie 6**

```python
lista = ["A", "B", "C"]
lista[0] = "X"
print(lista)
```

**Pytanie 7**

```python
slowo = "Kot"
slowo.upper()
print(slowo)
```

**Pytanie 8**

```python
print("na" in "banan")
```

**Pytanie 9**

```python
liczby = [4, 2, 8]
liczby.sort()
print(liczby)
```

**Pytanie 10**

Jaka jest odwrotna sekwencja komplementarna dla DNA `ATGC`?

### Odpowiedzi

1. `O`.
2. `n`.
3. `BCD`.
4. `moD`.
5. `4`.
6. `['X', 'B', 'C']`.
7. `Kot` — wywołanie `upper()` nie zmienia istniejącego napisu.
8. `True`.
9. `[2, 4, 8]`.
10. `GCAT` — komplementarna to `TACG`, a po odwróceniu `GCAT`.

---

## 21. Słowniczek najważniejszych pojęć

| Pojęcie | Proste wyjaśnienie |
|---|---|
| `str` | Typ danych służący do przechowywania tekstu. |
| `list` | Typ danych przechowujący wiele elementów w ustalonej kolejności. |
| Indeks | Numer miejsca elementu (zaczynając od 0). |
| Wycinek (`slice`) | Fragment tekstu lub listy pobrany za pomocą `[start:koniec]`. |
| `len()` | Liczba znaków w napisie albo elementów listy. |
| Metoda | Polecenie wywoływane po kropce, np. `tekst.lower()`. |
| `append()` | Dopisuje element na końcu listy. |
| `remove()` | Usuwa pierwsze wystąpienie wskazanej wartości. |
| `[::-1]` | Zwraca elementy w odwrotnej kolejności. |
| Komplementarna DNA | Sekwencja z zamienionymi zasadami: `A↔T`, `C↔G`. |
| Odwrotna komplementarna | Komplementarna DNA odczytana od końca. |

---

## 22. Podsumowanie

W tej lekcji nauczyłeś się dwóch bardzo ważnych sposobów przechowywania danych:

**Napis (`str`)** to tekst. Potrafisz pobierać jego znaki, wycinać fragmenty, zmieniać wielkość liter i przeszukiwać go. Napisów nie modyfikujemy znak po znaku — tworzymy nowy tekst.

**Lista (`list`)** przechowuje wiele elementów. Możesz odczytywać je przez indeksy, dodawać kolejne, usuwać, zmieniać ich kolejność oraz przeglądać wszystkie elementy w pętli `for`.

Na koniec połączyliśmy dotychczasową wiedzę w programie, który oblicza **odwrotną sekwencję komplementarną DNA** i wykrywa błędne dane wejściowe.

### Co dalej?

**Lekcja 5 — Funkcje i własne obliczenia.** Dowiesz się, jak stworzyć własne polecenia za pomocą `def`, przekazywać im dane i zwracać wyniki z `return`. Zrobimy też przelicznik mil na kilometry oraz program dzielenia z zabezpieczeniem przed dzieleniem przez zero.

**Lekcja 6 — Biblioteki i `math`.** Dopiero tam poznasz `import`, stopnie, radiany, sinus i cosinus.

> **Zadanie na koniec:** spróbuj zmienić projekt DNA tak, aby użytkownik mógł wielokrotnie wpisywać sekwencje i zakończyć pracę dopiero po podaniu słowa `koniec`. Wystarczy wiedza z lekcji 1–4.
