# Python od zera — Lekcja 7

**Poziom:** nauka od podstaw  
**Temat:** słowniki (`dict`) i krotki (`tuple`) — przechowywanie uporządkowanych informacji  
**Czas:** około 60–90 minut (razem z ćwiczeniami; trudniejsze zadania możesz dokończyć później)  
**Potrzebujesz:** Pythona 3 oraz edytora, np. Thonny lub Visual Studio Code.

> **Jak pracować z lekcją?** Czytaj rozdziały po kolei. Każdy przykład przepisz do pliku `.py`, uruchom i zmień w nim jedną wartość. Zanim zajrzysz do rozwiązań, spróbuj samodzielnie wykonać zadania. Gotowe programy znajdują się również w archiwum ZIP. Wszystkie pojęcia wyjaśniamy od podstaw.

## Czego nauczysz się w tej lekcji?

Po zakończeniu lekcji będziesz umieć:

- wyjaśnić, czym różni się **lista**, **słownik** i **krotka**;
- utworzyć słownik `dict`, odczytać wartość po **kluczu** i dodać nowy wpis;
- bezpiecznie sprawdzić, czy w słowniku istnieje dany klucz;
- korzystać z metod `get()`, `pop()`, `keys()`, `values()` i `items()`;
- przeglądać zawartość słownika w pętli `for`;
- tworzyć i rozpakowywać krotki `tuple`;
- wyjaśnić, co oznacza **zmienność danych**;
- połączyć słowniki i listy w prostym dzienniku ocen;
- napisać książkę kontaktów z menu, wyszukiwaniem i usuwaniem wpisów;
- rozwiązać 10 zadań i sprawdzić rozumienie kodu na 6 pytaniach.

---

## 1. Przypomnienie z poprzedniej lekcji

W lekcji 6 poznaliśmy moduł `math`, funkcje matematyczne oraz importowanie modułów.

```python
import math

kat = 30
radiany = math.radians(kat)

print(f"Sinus kąta {kat}° to {math.sin(radiany):.2f}")
```

**Wynik:**

```text
Sinus kąta 30° to 0.50
```

Z wcześniejszych lekcji znamy też **listy**:

```python
imiona = ["Ola", "Jan", "Maja"]

print(imiona[0])
print(len(imiona))
```

**Wynik:**

```text
Ola
3
```

Lista jest bardzo przydatna, gdy przechowujemy kilka elementów w określonej kolejności. Ale co zrobić, gdy chcemy przechowywać na przykład **nazwisko ucznia i jego ocenę**, **nazwę produktu i jego cenę** albo **imię kontaktu i numer telefonu**?

Z pomocą przychodzi **słownik**.

---

## 2. Czym jest słownik `dict`?

Wyobraź sobie zwykły słownik językowy. Wyszukujesz w nim **hasło**, a obok znajdziesz **wyjaśnienie**. Słownik Pythona działa podobnie: do każdego **klucza** przypisujemy **wartość**.

Przykład:

```python
uczen = {
    "imie": "Ola",
    "wiek": 16,
    "klasa": "2B"
}

print(uczen)
```

**Wynik:**

```text
{'imie': 'Ola', 'wiek': 16, 'klasa': '2B'}
```

**Wyjaśnienie:**

1. `uczen` to nazwa zmiennej.
2. Nawiasy klamrowe `{ }` otaczają zawartość słownika.
3. `"imie"`, `"wiek"` i `"klasa"` są **kluczami**.
4. `"Ola"`, `16` i `"2B"` to **wartości**.
5. Dwukropek `:` łączy klucz z wartością.
6. Przecinek oddziela kolejne pary.

**Para klucz–wartość** to podstawowy element słownika, np. `"wiek": 16`.

### Kiedy lista, a kiedy słownik?

```python
lista = ["Ola", 16, "2B"]
slownik = {"imie": "Ola", "wiek": 16, "klasa": "2B"}
```

Z listy możesz odczytać drugi element przez `lista[1]`, ale musisz pamiętać, co on oznacza. W słowniku pytasz wprost o `slownik["wiek"]` — kod sam podpowiada, o jaką informację chodzi.

| Cecha | Lista `list` | Słownik `dict` |
|---|---|---|
| Zapis | `[10, 20, 30]` | `{"a": 10, "b": 20}` |
| Odczyt | Numer pozycji, np. `[0]` | Klucz, np. `["a"]` |
| Do czego służy? | Kolekcja elementów | Powiązanie nazw z wartościami |
| Czy można zmieniać zawartość? | Tak | Tak |

**Ważne:** we współczesnym Pythonie słownik zachowuje kolejność dodawania kluczy. Mimo to podstawowym sposobem wyszukiwania wartości jest **klucz**, nie numer pozycji.

---

## 3. Jak odczytywać dane ze słownika?

```python
produkt = {
    "nazwa": "Zeszyt",
    "cena": 7.50,
    "ilosc": 12
}

print(produkt["nazwa"])
print(produkt["cena"])
```

**Wynik:**

```text
Zeszyt
7.5
```

W kwadratowych nawiasach podajemy **klucz**, a Python zwraca przypisaną mu wartość.

### A co, jeśli klucz nie istnieje?

```python
produkt = {"nazwa": "Zeszyt"}

# print(produkt["kolor"])  # KeyError: nie ma takiego klucza.
```

`KeyError` oznacza, że próbujemy odczytać nieistniejący klucz.

Dlatego przed odczytem możemy sprawdzić jego obecność:

```python
produkt = {"nazwa": "Zeszyt"}

if "kolor" in produkt:
    print(produkt["kolor"])
else:
    print("Brak informacji o kolorze.")
```

**Wynik:**

```text
Brak informacji o kolorze.
```

Operator `in` pyta tutaj o obecność **klucza**, a nie wartości.

### Metoda `get()` — bezpieczny odczyt

```python
produkt = {"nazwa": "Zeszyt", "cena": 7.50}

print(produkt.get("nazwa"))
print(produkt.get("kolor"))
print(produkt.get("kolor", "nie podano"))
```

**Wynik:**

```text
Zeszyt
None
nie podano
```

`get()` próbuje znaleźć klucz. Jeżeli go nie ma, zwraca `None` albo wartość domyślną podaną jako drugi argument.

**Zapamiętaj:** `slownik["klucz"]` zgłasza błąd dla brakującego klucza, natomiast `slownik.get("klucz")` pozwala takiego błędu uniknąć.

---

## 4. Dodawanie i zmiana wpisów

Słowniki można modyfikować.

```python
uczen = {"imie": "Ola", "wiek": 16}

uczen["wiek"] = 17
uczen["miasto"] = "Kraków"

print(uczen)
```

**Wynik:**

```text
{'imie': 'Ola', 'wiek': 17, 'miasto': 'Kraków'}
```

**Co się stało?**

1. `uczen["wiek"] = 17` zmieniło istniejącą wartość.
2. `uczen["miasto"] = "Kraków"` dodało nową parę klucz–wartość.

To bardzo wygodne: **ten sam zapis służy do dodawania i aktualizowania danych**.

### Liczenie wpisów: `len()`

```python
oceny = {"Ola": 5, "Jan": 4, "Maja": 6}

print(len(oceny))
```

**Wynik:** `3` — słownik zawiera trzy klucze.

### Ważna zasada: klucz jest unikalny

```python
punkty = {
    "Ala": 10,
    "Ala": 20
}

print(punkty["Ala"])
```

**Wynik:** `20`.

Słownik nie przechowuje tutaj dwóch osobnych wpisów dla `"Ala"`. Druga wartość zastępuje pierwszą. Jeśli potrzebujesz kilku ocen jednego ucznia, wykorzystasz **listę jako wartość** — zrobimy to w dalszej części lekcji.

---

## 5. Usuwanie danych ze słownika

Najwygodniejsza na początek jest metoda `pop()`:

```python
ceny = {"chleb": 5, "mleko": 4, "jajka": 12}

usunieta_cena = ceny.pop("mleko")

print(usunieta_cena)
print(ceny)
```

**Wynik:**

```text
4
{'chleb': 5, 'jajka': 12}
```

`pop()` usuwa wpis i jednocześnie zwraca jego wartość.

Jeśli klucz może nie istnieć, podaj domyślną wartość:

```python
ceny = {"chleb": 5}

wynik = ceny.pop("mleko", None)
print(wynik)
```

**Wynik:** `None` — nie było czego usuwać.

Możesz też spotkać zapis `del ceny["chleb"]`, który usuwa wpis, ale nie zwraca jego wartości. W przypadku nieistniejącego klucza zgłosi `KeyError`.

**Uwaga:** `pop()` na słowniku przyjmuje **klucz**. `pop()` na liście, którą poznałeś wcześniej, działa inaczej: domyślnie usuwa ostatni element listy.

---

## 6. Pętle i słowniki: `keys()`, `values()`, `items()`

Słowniki świetnie współpracują z pętlą `for`.

### Wyświetlanie kluczy

```python
oceny = {"Ola": 5, "Jan": 4, "Maja": 6}

for imie in oceny:
    print(imie)
```

**Wynik:**

```text
Ola
Jan
Maja
```

Pętla `for` przechodząca po słowniku domyślnie pobiera **klucze**. Taki sam efekt uzyskasz przez `for imie in oceny.keys():`.

### Wyświetlanie wartości

```python
oceny = {"Ola": 5, "Jan": 4, "Maja": 6}

for ocena in oceny.values():
    print(ocena)
```

**Wynik:**

```text
5
4
6
```

### Jednoczesny dostęp do klucza i wartości

```python
oceny = {"Ola": 5, "Jan": 4, "Maja": 6}

for imie, ocena in oceny.items():
    print(f"{imie}: {ocena}")
```

**Wynik:**

```text
Ola: 5
Jan: 4
Maja: 6
```

`items()` dostarcza kolejne pary **(klucz, wartość)**. Dzięki zapisowi `imie, ocena` każda część trafia do osobnej zmiennej. W rozdziale o krotkach wyjaśnimy dokładnie, jak to działa.

### Liczenie sumy wartości

```python
punkty = {"Ola": 10, "Jan": 15, "Maja": 8}

suma = 0
for wartosc in punkty.values():
    suma += wartosc

print(f"Łącznie: {suma} punktów")
```

**Wynik:** `Łącznie: 33 punktów`.

### Sortowanie kluczy

Jeśli chcesz wyświetlić uczniów alfabetycznie:

```python
oceny = {"Ola": 5, "Jan": 4, "Maja": 6}

for imie in sorted(oceny):
    print(f"{imie}: {oceny[imie]}")
```

**Wynik:**

```text
Jan: 4
Maja: 6
Ola: 5
```

`sorted()` tworzy posortowaną listę kluczy. Sam słownik pozostaje bez zmian.

---

## 7. Jakie wartości i klucze może mieć słownik?

Wartością może być liczba, tekst, lista, a nawet kolejny słownik.

```python
uczen = {
    "imie": "Ola",
    "wiek": 16,
    "oceny": [4, 5, 6],
    "aktywny": True
}

print(uczen["oceny"])
print(uczen["oceny"][0])
```

**Wynik:**

```text
[4, 5, 6]
4
```

Najpierw `uczen["oceny"]` odczytuje listę, a potem `[0]` wybiera jej pierwszy element.

**Klucz** musi należeć do typu, który może być użyty jako klucz słownika. Na tym etapie najlepiej używać napisów (`str`) albo liczb (`int`). **Lista nie może być kluczem**, ponieważ można zmieniać jej zawartość. Poznamy też krotki, które w wielu przypadkach nadają się na klucze.

### Przykład z listą wewnątrz słownika

```python
dziennik = {"Ola": [5, 4], "Jan": [3, 5, 4]}

dziennik["Ola"].append(6)

print(dziennik["Ola"])
print(sum(dziennik["Ola"]) / len(dziennik["Ola"]))
```

**Wynik:**

```text
[5, 4, 6]
5.0
```

`sum()` dodaje wartości liczbowe, a `len()` podaje ich liczbę. Dzięki temu możemy obliczyć średnią.

---

## 8. Czym jest krotka `tuple`?

**Krotka** (ang. *tuple*) to uporządkowany zestaw elementów. Przypomina listę, ale ma istotną różnicę: **po utworzeniu nie można zmienić, dodać ani usunąć jej elementów**.

```python
punkt = (3, 7)

print(punkt)
print(punkt[0])
print(punkt[1])
```

**Wynik:**

```text
(3, 7)
3
7
```

Podobnie jak w liście, pierwszy element ma indeks `0`.

### Lista kontra krotka

```python
lista = [3, 7]
krotka = (3, 7)

lista[0] = 10
print(lista)

# krotka[0] = 10  # TypeError: elementów krotki nie można zmieniać.
```

**Wynik:**

```text
[10, 7]
```

| Cecha | Lista | Krotka |
|---|---|---|
| Zapis | `[3, 7]` | `(3, 7)` |
| Indeksowanie | Tak | Tak |
| Pętla `for` | Tak | Tak |
| Zmiana elementu | Tak | Nie |
| `append()` i `remove()` | Tak | Nie |

### Krotka z jednym elementem

To ważna pułapka:

```python
a = (5)
b = (5,)

print(type(a))
print(type(b))
```

**Wynik:**

```text
<class 'int'>
<class 'tuple'>
```

**To przecinek tworzy jednoelementową krotkę**. Sam nawias `(5)` oznacza po prostu liczbę pięć w nawiasach.

### Krotka bez nawiasów

```python
wspolrzedne = 10, 20
print(wspolrzedne)
```

**Wynik:** `(10, 20)`. Nawiasy są zwykle pomocne dla czytelności, ale nie zawsze konieczne.

---

## 9. Rozpakowywanie krotek

Możemy przypisać elementy krotki do kilku zmiennych naraz:

```python
punkt = (4, 9)

x, y = punkt

print(x)
print(y)
```

**Wynik:**

```text
4
9
```

To właśnie **rozpakowywanie**. Liczba zmiennych musi zgadzać się z liczbą elementów krotki.

Dzięki temu zrozumiesz zapis poznany w rozdziale 6:

```python
ceny = {"jabłko": 3, "gruszka": 4}

for nazwa, cena in ceny.items():
    print(nazwa, cena)
```

Metoda `items()` udostępnia pary, które możemy rozpakować do dwóch zmiennych.

### Funkcja może zwrócić kilka wartości

```python
def wymiary_prostokata():
    return 4, 6

szerokosc, wysokosc = wymiary_prostokata()
print(szerokosc * wysokosc)
```

**Wynik:** `24`.

Zapis `return 4, 6` zwraca krotkę zawierającą dwie wartości. Możemy je od razu rozpakować.

### Kiedy używać krotek?

Dobre przykłady to: współrzędne punktu `(x, y)`, dzień i miesiąc `(6, 11)`, kolor RGB `(255, 0, 0)` albo stały zestaw ustawień.

**Ważne doprecyzowanie:** niezmienność krotki dotyczy jej elementów. Jeśli jednym z elementów jest lista, zawartość tej wewnętrznej listy nadal można zmieniać. Na początek korzystaj głównie z krotek liczb i napisów.

---

## 10. Trzy struktury danych — kiedy której użyć?

Przedstawmy to na jednym przykładzie: informacje o trzech uczniach.

**Lista** — gdy ważna jest kolekcja nazwisk:

```python
uczniowie = ["Ola", "Jan", "Maja"]
```

**Słownik** — gdy chcemy powiązać ucznia z oceną:

```python
oceny = {"Ola": 5, "Jan": 4, "Maja": 6}
```

**Krotka** — gdy przechowujemy ustaloną parę współrzędnych:

```python
miejsce = (3, 5)
```

Nie ma jednej struktury najlepszej do wszystkiego. Wybór zależy od tego, **jakich informacji potrzebujesz i co zamierzasz z nimi zrobić**.

### Małe ćwiczenie bez komputera

Zastanów się, co wybrać w każdej sytuacji:

1. Lista książek do przeczytania, którą często uzupełniasz.
2. Cennik, w którym każda nazwa produktu ma swoją cenę.
3. Współrzędne punktu na mapie, których nie chcesz przypadkowo zmienić.

**Odpowiedzi:** 1 — lista, 2 — słownik, 3 — krotka.

---

## 11. Mini-projekt: prosty dziennik ocen

Połączmy **słownik** z **listą**, aby zapamiętać kilka ocen jednego ucznia.

```python
dziennik = {
    "Ola": [4, 5, 6],
    "Jan": [3, 4],
    "Maja": [5, 5, 6]
}

for imie, oceny in dziennik.items():
    srednia = sum(oceny) / len(oceny)
    print(f"{imie}: średnia {srednia:.2f}")
```

**Wynik:**

```text
Ola: średnia 5.00
Jan: średnia 3.50
Maja: średnia 5.33
```

**Wyjaśnienie:**

1. Kluczem jest imię ucznia.
2. Wartością jest lista ocen.
3. `items()` pozwala odczytać imię i przypisaną mu listę.
4. `sum(oceny)` liczy sumę ocen.
5. `len(oceny)` mówi, ile ocen zostało wpisanych.
6. `:.2f` wyświetla średnią z dwoma miejscami po przecinku.

**Uwaga:** w tym przykładzie każdy uczeń ma przynajmniej jedną ocenę. Dla pustej listy `len(oceny)` byłoby równe zero, dlatego w rozbudowanych programach należy taki przypadek sprawdzać.

### Dodatkowe wyzwanie

Dodaj uczniowi `"Jan"` ocenę `5` przez `append()`, a następnie uruchom program ponownie. Sprawdź, jak zmieni się jego średnia.

---

## 12. Projekt główny — własna książka kontaktów

Stworzymy program, który przechowuje **imię kontaktu i numer telefonu**, a także pozwala dodawać, wyszukiwać, wyświetlać i usuwać wpisy.

Przykładowe menu:

```text
=== KSIĄŻKA KONTAKTÓW ===
1. Dodaj lub zmień kontakt
2. Znajdź kontakt
3. Pokaż wszystkie kontakty
4. Usuń kontakt
5. Zakończ
Wybierz opcję:
```

Najpierw zaprojektujemy program etapami.

### Krok 1: miejsce na dane

```python
kontakty = {}
```

Pusty słownik `{}` będzie przechowywał kontakty. **Nie używamy tu pustej listy `[]`**, ponieważ potrzebujemy powiązania *imię → numer telefonu*.

### Krok 2: dodawanie kontaktu

```python
imie = input("Podaj imię: ").strip()
numer = input("Podaj numer: ").strip()

if imie != "" and numer != "":
    kontakty[imie] = numer
    print("Kontakt zapisany.")
else:
    print("Imię i numer nie mogą być puste.")
```

`.strip()` usuwa zbędne spacje na początku i końcu tekstu. Numer telefonu przechowujemy jako **napis**, a nie liczbę — może mieć znak `+` lub zaczynać się od zera.

### Krok 3: wyszukiwanie

```python
imie = input("Kogo szukasz? ").strip()

if imie in kontakty:
    print(f"Numer: {kontakty[imie]}")
else:
    print("Nie znaleziono kontaktu.")
```

### Krok 4: wyświetlanie kontaktów

```python
if len(kontakty) == 0:
    print("Książka kontaktów jest pusta.")
else:
    for imie, numer in kontakty.items():
        print(f"{imie}: {numer}")
```

### Krok 5: usuwanie kontaktu

```python
imie = input("Który kontakt usunąć? ").strip()

if imie in kontakty:
    kontakty.pop(imie)
    print("Kontakt usunięty.")
else:
    print("Nie znaleziono kontaktu.")
```

### Krok 6: połączenie wszystkiego w menu

Poniżej znajduje się kompletny program. Wykorzystuje pętlę `while`, instrukcje `if`, `elif`, `else` oraz operacje na słowniku.

```python
kontakty = {}

while True:
    print("\n=== KSIĄŻKA KONTAKTÓW ===")
    print("1. Dodaj lub zmień kontakt")
    print("2. Znajdź kontakt")
    print("3. Pokaż wszystkie kontakty")
    print("4. Usuń kontakt")
    print("5. Zakończ")

    wybor = input("Wybierz opcję: ").strip()

    if wybor == "1":
        imie = input("Podaj imię: ").strip()
        numer = input("Podaj numer: ").strip()

        if imie != "" and numer != "":
            kontakty[imie] = numer
            print("Kontakt zapisany.")
        else:
            print("Imię i numer nie mogą być puste.")

    elif wybor == "2":
        imie = input("Kogo szukasz? ").strip()
        numer = kontakty.get(imie)

        if numer is None:
            print("Nie znaleziono kontaktu.")
        else:
            print(f"Numer: {numer}")

    elif wybor == "3":
        if len(kontakty) == 0:
            print("Książka kontaktów jest pusta.")
        else:
            for imie in sorted(kontakty):
                print(f"{imie}: {kontakty[imie]}")

    elif wybor == "4":
        imie = input("Który kontakt usunąć? ").strip()

        if imie in kontakty:
            kontakty.pop(imie)
            print("Kontakt usunięty.")
        else:
            print("Nie znaleziono kontaktu.")

    elif wybor == "5":
        print("Do zobaczenia!")
        break

    else:
        print("Nie ma takiej opcji. Wybierz liczbę od 1 do 5.")
```

### Jak przetestować książkę kontaktów?

1. Wybierz `3` przy pustej książce: powinien pojawić się komunikat o braku kontaktów.
2. Dodaj `Ala` i numer `012345678`, następnie wybierz `2` i wyszukaj `Ala`.
3. Dodaj `Ola` i numer `+48123456789`, a potem wybierz `3`.
4. Zmień numer `Ala` przez ponowne wybranie opcji `1`.
5. Usuń `Ola`, a potem spróbuj wyszukać nieistniejący kontakt.
6. Wpisz `9` i sprawdź, czy program nie kończy pracy przez pomyłkę.
7. Wybierz `5`, aby zakończyć program.

**Ważna informacja:** kontakty są przechowywane tylko w pamięci działającego programu. **Po zamknięciu programu znikną**. Trwałego zapisywania danych do plików nauczymy się w kolejnych lekcjach.

### Samodzielne rozszerzenie projektu

Spróbuj dodać nową opcję `6. Ile mam kontaktów?`, która korzysta z `len(kontakty)`. Pamiętaj też o zmianie tekstu informującego o nieprawidłowym wyborze.

---

## 13. Typowe błędy początkujących

### Błąd A — traktowanie słownika jak listy

```python
uczen = {"imie": "Ola", "wiek": 16}

# print(uczen[0])  # KeyError: nie istnieje klucz 0.
print(uczen["imie"])
```

**Poprawka:** w słowniku podawaj klucz, na przykład `"imie"`.

### Błąd B — zapomniany dwukropek w słowniku

Niepoprawny zapis: `{"imie" "Ola"}` nie tworzy pary klucz–wartość. Poprawnie:

```python
uczen = {"imie": "Ola"}
```

### Błąd C — błędne oczekiwanie po `in`

```python
oceny = {"Ola": 5}

print("Ola" in oceny)
print(5 in oceny)
```

**Wynik:**

```text
True
False
```

`in` sprawdza **klucze**. Jeśli chcesz sprawdzić wartości, użyj `5 in oceny.values()`.

### Błąd D — zmiana elementu krotki

```python
punkt = (3, 5)

# punkt[0] = 10  # TypeError: krotki są niezmienne.
print(punkt)
```

Jeśli współrzędne mają się zmieniać, rozważ listę albo utworzenie nowej krotki.

### Błąd E — zapomniany przecinek w jednoelementowej krotce

```python
print(type((7)))
print(type((7,)))
```

Zwróć uwagę, że tylko drugi zapis tworzy krotkę.

### Błąd F — dzielenie przez zero w dzienniku ocen

```python
oceny = []

if len(oceny) > 0:
    print(sum(oceny) / len(oceny))
else:
    print("Brak ocen do obliczenia średniej.")
```

### Błąd G — modyfikacja słownika w trakcie przechodzenia po nim

Unikaj usuwania kluczy bezpośrednio w pętli `for klucz in slownik`, bo może to wywołać `RuntimeError`. W naszej książce kontaktów usuwanie wykonywane jest poza pętlą wyświetlającą kontakty.

### Błąd H — błędny typ numeru telefonu

```python
telefon = "+48123456789"
print(telefon)
```

Numer telefonu **nie jest wielkością do obliczeń**. Jako `str` zachowa `+` i zera na początku.

---

## 14. Dobre nawyki programowania

- Stosuj zrozumiałe nazwy: `oceny`, `kontakty`, `numer`, a nie tylko `x` czy `a`.
- Gdy klucz może nie istnieć, wybierz `get()` albo sprawdzenie `in`.
- Gdy potrzebujesz zarówno klucza, jak i wartości, użyj `items()`.
- Nie mieszaj numerów telefonów z liczbami używanymi w obliczeniach.
- Przed obliczaniem średniej sprawdź, czy lista nie jest pusta.
- W programach z `input()` sprawdzaj, czy użytkownik wpisał sensowne dane.
- Unikaj zbędnego powtarzania kodu. W kolejnych projektach możesz przenosić operacje do funkcji `def`.

### Miniściąga

```python
# Słownik:
oceny = {"Ola": 5, "Jan": 4}
print(oceny["Ola"])
print(oceny.get("Maja", "brak"))
oceny["Maja"] = 6

for imie, ocena in oceny.items():
    print(imie, ocena)

oceny.pop("Jan")

# Krotka:
punkt = (3, 7)
x, y = punkt
print(x, y)
```

---

## 15. Sprawdź, czy rozumiesz pojęcia

Spróbuj odpowiedzieć własnymi słowami, bez uruchamiania kodu:

1. Co oznaczają **klucz** i **wartość** w słowniku?
2. Dlaczego `slownik["brak"]` może zgłosić błąd?
3. Co robi `get("brak", 0)`?
4. Co daje `items()` w pętli `for`?
5. Jak rozpoznasz listę, słownik i krotkę po ich zapisie?
6. Dlaczego nie da się wykonać `punkt[0] = 5`, jeśli `punkt` jest krotką?
7. Po co w zapisie `(5,)` potrzebny jest przecinek?
8. Dlaczego numer telefonu zapisujemy jako `str`?

---

## 16. Zadania do samodzielnego wykonania

**Instrukcja:** każde zadanie zapisz w osobnym pliku, np. `zadanie_01.py`. Nie zaglądaj do odpowiedzi, dopóki nie spróbujesz samodzielnie.

### Zadanie 1 — Wizytówka ucznia (łatwe)

Utwórz słownik `uczen` z kluczami `"imie"`, `"wiek"` i `"klasa"`. Wpisz przykładowe dane. Wyświetl trzy informacje, każdą w osobnej linijce.

**Przykładowy wynik:**

```text
Imię: Ola
Wiek: 16
Klasa: 2B
```

**Podpowiedź:** użyj `uczen["imie"]` oraz f-stringów.

### Zadanie 2 — Cennik sklepu (łatwe)

Przygotuj słownik z cenami trzech produktów. Zapytaj użytkownika o nazwę produktu i wyświetl cenę albo napis `Nie ma takiego produktu.`.

**Podpowiedź:** przyda się `if nazwa in cennik:` lub `get()`.

### Zadanie 3 — Zmiana oceny (łatwe)

Utwórz słownik `{"Ola": 4, "Jan": 3}`. Zmień ocenę Oli na `5`, dodaj Maję z oceną `6` i wyświetl cały słownik.

**Oczekiwany wynik:** `{'Ola': 5, 'Jan': 3, 'Maja': 6}`.

### Zadanie 4 — Suma punktów (średnie)

Dany jest słownik `{"Ala": 8, "Bartek": 12, "Celina": 10}`. Oblicz sumę punktów bez ręcznego dodawania każdej wartości.

**Oczekiwany wynik:** `Suma punktów: 30`.

**Podpowiedź:** możesz użyć pętli `for` i `values()`.

### Zadanie 5 — Licznik liter (średnie)

Poproś użytkownika o słowo. Zbuduj słownik pokazujący, ile razy pojawia się każda litera. Dla słowa `kakao` wynik powinien być równoważny `{'k': 2, 'a': 2, 'o': 1}`.

**Podpowiedź:** przejdź po literach w pętli i wykorzystaj `get(litera, 0)`.

### Zadanie 6 — Krotka i prostokąt (średnie)

Zapisz szerokość i wysokość prostokąta w krotce `(4, 7)`. Rozpakuj wartości do dwóch zmiennych, a następnie oblicz pole i obwód.

**Oczekiwany wynik:** pole `28`, obwód `22`.

### Zadanie 7 — Lista zakupów z cenami (średnie)

Utwórz słownik `{"chleb": 5.50, "mleko": 4.20, "ser": 9.30}`. Wyświetl nazwy i ceny produktów, a na końcu sumę do zapłaty.

**Oczekiwany wynik:** suma `19.00 zł`.

**Podpowiedź:** `items()` i `:.2f`.

### Zadanie 8 — Dziennik ocen (trudniejsze)

Dany jest słownik `{"Ola": [4, 5, 6], "Jan": [3, 3, 4], "Maja": [6, 5]}`. Wyświetl średnią ocen każdego ucznia, zaokrągloną do dwóch miejsc po przecinku.

**Podpowiedź:** `sum(lista) / len(lista)`.

### Zadanie 9 — Usuwanie kontaktu (trudniejsze)

Utwórz słownik z trzema numerami telefonów. Zapytaj, jaki kontakt usunąć. Jeśli istnieje — usuń go i wypisz pozostałe wpisy; jeśli nie — wyświetl stosowny komunikat.

**Podpowiedź:** połącz `in` i `pop()`.

### Zadanie 10 — Miniankieta (trudniejsze)

Napisz program, który pyta użytkownika o imię, miasto i ulubiony przedmiot szkolny, zapisuje te dane w słowniku, a następnie wypisuje je za pomocą pętli `for` z `items()`.

**Przykładowy wynik:**

```text
imie: Ola
miasto: Gdańsk
przedmiot: matematyka
```

### Zadanie dodatkowe — Ranking wyników

Dany jest słownik `{"Ola": 12, "Jan": 18, "Maja": 15}`. Znajdź ucznia z największą liczbą punktów **bez stosowania nowej biblioteki**. Wystarczą pętla `for` i instrukcja `if`.

**Oczekiwany wynik:** `Najlepszy wynik: Jan — 18 punktów`.

---

## 17. Co wyświetli ten program? — sprawdź rozumienie

Zanim uruchomisz przykłady, zapisz przewidywany wynik na kartce. Odpowiedzi znajdziesz na końcu lekcji.

### Pytanie 1

```python
dane = {"a": 2, "b": 4}
print(dane["b"])
```

### Pytanie 2

```python
dane = {"x": 5}
print(dane.get("y", 10))
```

### Pytanie 3

```python
punkty = {"Ala": 3}
punkty["Ala"] = 7
print(len(punkty))
print(punkty["Ala"])
```

### Pytanie 4

```python
punkt = (8, 2)
a, b = punkt
print(a - b)
```

### Pytanie 5

```python
oceny = {"Ola": [3, 5]}
oceny["Ola"].append(4)
print(len(oceny["Ola"]))
```

### Pytanie 6

```python
produkty = {"chleb": 5, "mleko": 4}
print("ser" in produkty)
print(4 in produkty.values())
```

---
## 18. Rozwiązania zadań — zajrzyj po samodzielnej próbie

Poniższe programy są **przykładowymi rozwiązaniami**. Ten sam problem można rozwiązać na kilka poprawnych sposobów. Nie musisz mieć identycznego kodu, jeśli Twój program spełnia polecenie i działa prawidłowo.

### Rozwiązanie 1 — Wizytówka ucznia

```python
uczen = {
    "imie": "Ola",
    "wiek": 16,
    "klasa": "2B"
}

print(f"Imię: {uczen['imie']}")
print(f"Wiek: {uczen['wiek']}")
print(f"Klasa: {uczen['klasa']}")
```

**Dlaczego działa?** W słowniku każde pole ma nazwę (klucz). Odczytujemy wartości po kluczach `"imie"`, `"wiek"` i `"klasa"`, dzięki czemu nie musimy zapamiętywać numerów pozycji. W f-stringu można stosować pojedyncze apostrofy wokół kluczy.

### Rozwiązanie 2 — Cennik sklepu

```python
cennik = {
    "chleb": 5.50,
    "mleko": 4.20,
    "ser": 9.30
}

nazwa = input("Podaj nazwę produktu: ").strip().lower()

if nazwa in cennik:
    print(f"Cena: {cennik[nazwa]:.2f} zł")
else:
    print("Nie ma takiego produktu.")
```

**Dlaczego działa?** Metoda `strip()` usuwa niepotrzebne spacje, a `lower()` zamienia litery na małe. Operator `in` sprawdza, czy klucz istnieje. Dopiero wtedy odczytujemy cenę, co chroni nas przed `KeyError`.

### Rozwiązanie 3 — Zmiana oceny

```python
oceny = {"Ola": 4, "Jan": 3}

oceny["Ola"] = 5
oceny["Maja"] = 6

print(oceny)
```

**Wynik:**

```text
{'Ola': 5, 'Jan': 3, 'Maja': 6}
```

**Dlaczego działa?** Przypisanie wartości pod istniejącym kluczem zmienia ocenę Oli, natomiast przypisanie pod nowym kluczem dodaje Maję.

### Rozwiązanie 4 — Suma punktów

```python
punkty = {"Ala": 8, "Bartek": 12, "Celina": 10}

suma = 0

for wynik in punkty.values():
    suma += wynik

print(f"Suma punktów: {suma}")
```

**Wynik:** `Suma punktów: 30`.

**Dlaczego działa?** `values()` zwraca kolejne wyniki punktowe, a instrukcja `suma += wynik` dodaje je do bieżącej sumy. Można też napisać `sum(punkty.values())`, ale pokazana pętla pozwala prześledzić obliczenie krok po kroku.

### Rozwiązanie 5 — Licznik liter

```python
slowo = input("Podaj słowo: ").strip().lower()
licznik = {}

for litera in slowo:
    licznik[litera] = licznik.get(litera, 0) + 1

print(licznik)
```

**Przykład:** dla `kakao` otrzymamy `{'k': 2, 'a': 2, 'o': 1}`.

**Dlaczego działa?** Najpierw tworzymy pusty słownik. Dla każdej litery `get(litera, 0)` pobiera dotychczasowy licznik albo zero, jeśli litery jeszcze nie było. Dodajemy jeden i zapisujemy nową wartość. Program liczy wszystkie znaki w podanym napisie, również spacje, jeśli użytkownik wpisze więcej niż jedno słowo.

### Rozwiązanie 6 — Krotka i prostokąt

```python
wymiary = (4, 7)
szerokosc, wysokosc = wymiary

pole = szerokosc * wysokosc
obwod = 2 * (szerokosc + wysokosc)

print(f"Pole: {pole}")
print(f"Obwód: {obwod}")
```

**Wynik:**

```text
Pole: 28
Obwód: 22
```

**Dlaczego działa?** Krotka przechowuje dwa wymiary. Instrukcja `szerokosc, wysokosc = wymiary` rozpakowuje je do dwóch zmiennych, które następnie wykorzystujemy we wzorach.

### Rozwiązanie 7 — Lista zakupów z cenami

```python
produkty = {
    "chleb": 5.50,
    "mleko": 4.20,
    "ser": 9.30
}

razem = 0

for nazwa, cena in produkty.items():
    print(f"{nazwa}: {cena:.2f} zł")
    razem += cena

print(f"Do zapłaty: {razem:.2f} zł")
```

**Wynik:**

```text
chleb: 5.50 zł
mleko: 4.20 zł
ser: 9.30 zł
Do zapłaty: 19.00 zł
```

**Dlaczego działa?** `items()` pozwala w jednej pętli otrzymać nazwę i cenę. Każdą cenę dodajemy do `razem`, a zapis `:.2f` zapewnia dwa miejsca po przecinku na ekranie. To ćwiczenie szkolne; w prawdziwych rozliczeniach finansowych stosuje się dokładniejsze podejście do kwot, np. `Decimal`.

### Rozwiązanie 8 — Dziennik ocen

```python
dziennik = {
    "Ola": [4, 5, 6],
    "Jan": [3, 3, 4],
    "Maja": [6, 5]
}

for imie, oceny in dziennik.items():
    if len(oceny) > 0:
        srednia = sum(oceny) / len(oceny)
        print(f"{imie}: {srednia:.2f}")
    else:
        print(f"{imie}: brak ocen")
```

**Wynik:**

```text
Ola: 5.00
Jan: 3.33
Maja: 5.50
```

**Dlaczego działa?** Wartością w słowniku jest **lista ocen**. Po wybraniu ucznia obliczamy sumę ocen i dzielimy ją przez liczbę elementów. Sprawdzamy również, czy lista nie jest pusta, aby nie dzielić przez zero.

### Rozwiązanie 9 — Usuwanie kontaktu

```python
kontakty = {
    "Ola": "012345678",
    "Jan": "+48111222333",
    "Maja": "987654321"
}

imie = input("Który kontakt usunąć? ").strip()

if imie in kontakty:
    kontakty.pop(imie)
    print("Kontakt usunięty.")
else:
    print("Nie znaleziono kontaktu.")

for nazwa, numer in kontakty.items():
    print(f"{nazwa}: {numer}")
```

**Dlaczego działa?** `in` sprawdza istnienie kontaktu, a `pop()` usuwa go ze słownika. Końcowa pętla pokazuje aktualną zawartość po próbie usunięcia.

### Rozwiązanie 10 — Miniankieta

```python
imie = input("Jak masz na imię? ").strip()
miasto = input("W jakim mieście mieszkasz? ").strip()
przedmiot = input("Jaki przedmiot lubisz najbardziej? ").strip()

ankieta = {
    "imie": imie,
    "miasto": miasto,
    "przedmiot": przedmiot
}

for pytanie, odpowiedz in ankieta.items():
    print(f"{pytanie}: {odpowiedz}")
```

**Dlaczego działa?** Dane użytkownika trafiają do zmiennych, a później do słownika. Pętla `for` wyświetla wszystkie pary, więc nie trzeba osobno wypisywać każdego pola.

### Rozwiązanie zadania dodatkowego — Ranking wyników

```python
punkty = {"Ola": 12, "Jan": 18, "Maja": 15}

najlepszy_uczen = ""
najwiecej_punktow = -1

for imie, wynik in punkty.items():
    if wynik > najwiecej_punktow:
        najlepszy_uczen = imie
        najwiecej_punktow = wynik

print(f"Najlepszy wynik: {najlepszy_uczen} — {najwiecej_punktow} punktów")
```

**Wynik:** `Najlepszy wynik: Jan — 18 punktów`.

**Dlaczego działa?** Na początku przyjmujemy wynik `-1`, ponieważ w tym ćwiczeniu wszystkie punkty są nieujemne. Pętla porównuje kolejne wyniki i zapamiętuje największy. W ogólniejszym programie trzeba dodatkowo obsłużyć pusty słownik albo możliwość ujemnych wyników.

---

## 19. Odpowiedzi — „Co wyświetli ten program?”

### Pytanie 1

```text
4
```

Wartość przypisana do klucza `"b"` to `4`.

### Pytanie 2

```text
10
```

Nie ma klucza `"y"`, więc metoda `get()` zwraca podaną wartość domyślną `10`.

### Pytanie 3

```text
1
7
```

Ponowne przypisanie pod kluczem `"Ala"` zmienia wartość, ale nie tworzy drugiego klucza.

### Pytanie 4

```text
6
```

Krotka `(8, 2)` zostaje rozpakowana, więc `a = 8`, `b = 2`, a różnica wynosi `6`.

### Pytanie 5

```text
3
```

Do listy ocen Oli dodajemy trzecią ocenę. Słownik nadal ma tylko jeden klucz, ale lista zawiera już trzy elementy.

### Pytanie 6

```text
False
True
```

`"ser" in produkty` sprawdza klucze — tego klucza nie ma. `4 in produkty.values()` sprawdza wartości — liczba `4` jest ceną mleka.

---

## 20. Podsumowanie lekcji

W tej lekcji poznaliśmy dwa kolejne sposoby przechowywania danych.

**Słownik (`dict`)** wiąże unikalne klucze z wartościami. Dzięki niemu możesz tworzyć cenniki, kontakty, dzienniki ocen i inne proste zbiory informacji. Najważniejsze poznane narzędzia to:

- `slownik[klucz]` — odczyt lub przypisanie;
- `slownik.get(klucz, domyslna)` — bezpieczny odczyt;
- `klucz in slownik` — sprawdzanie klucza;
- `slownik.pop(klucz)` — usunięcie wpisu;
- `keys()`, `values()` i `items()` — przeglądanie zawartości.

**Krotka (`tuple`)** to uporządkowany, niezmienny zestaw elementów. Można go odczytywać po indeksach i rozpakowywać do kilku zmiennych, ale nie można zmieniać poszczególnych elementów po utworzeniu krotki.

Potrafisz już wybrać między listą, słownikiem i krotką oraz połączyć je w jednym programie. To kolejny krok od prostych ćwiczeń do samodzielnego tworzenia aplikacji.

### Samokontrola przed następną lekcją

Zaznacz, co potrafisz już wykonać bez podpowiedzi:

- [ ] Tworzę słownik z trzema wpisami.
- [ ] Odczytuję wartość po kluczu i rozumiem `KeyError`.
- [ ] Dodaję, zmieniam i usuwam wpisy.
- [ ] Wyświetlam wszystkie pary za pomocą `items()`.
- [ ] Rozpakowuję krotkę do dwóch zmiennych.
- [ ] Umiem obliczyć średnią ocen z listy przechowywanej w słowniku.
- [ ] Rozumiem, dlaczego książka kontaktów traci dane po zamknięciu programu.

---

## 21. Co dalej? — Lekcja 8

**Następny temat: pliki tekstowe — jak zachowywać dane po zakończeniu programu.**

Poznasz m.in. `open()`, `with`, odczyt i zapis tekstu, a także podstawy obsługi błędów przy pracy z plikami. Dzięki temu rozbudujemy książkę kontaktów z lekcji 7 tak, aby wpisy nie znikały po zamknięciu programu.

> **Wskazówka na koniec:** wróć do programu z książką kontaktów, zamień przykładowe dane i dodaj przynajmniej jedną własną funkcję. Najwięcej uczysz się wtedy, kiedy samodzielnie modyfikujesz program i sprawdzasz efekty.
