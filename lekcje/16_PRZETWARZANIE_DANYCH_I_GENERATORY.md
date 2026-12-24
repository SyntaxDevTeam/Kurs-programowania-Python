# Python w praktyce — Poziom II — Lekcja 6 (16)

**Poziom:** średniozaawansowany — poziom II  
**Temat:** przetwarzanie danych — wyrażenia składane, sortowanie, kolekcje, iteratory i generatory  
**Czas:** około 60–90 minut (teoria i podstawowe ćwiczenia); projekt i trudniejsze zadania można rozłożyć na drugie spotkanie  
**Potrzebujesz:** Pythona 3.10 lub nowszego oraz edytora, np. Thonny lub Visual Studio Code.

> **Jak pracować z lekcją?** Przeczytaj opis i przewiduj wyniki przed uruchomieniem przykładów. Kod zadań i pytań sprawdzających nie ma przycisku uruchamiania. Rozwiązania znajdziesz na końcu. Projekt wieloplikowy uruchamiaj z paczki ZIP.

## Czego nauczysz się w tej lekcji?

- odróżniać filtrowanie, przekształcanie, sortowanie i podsumowanie danych;
- zamieniać proste pętle na czytelne wyrażenia składane;
- używać zbiorów, słowników, `Counter` i `defaultdict`;
- sortować obiekty za pomocą `key` oraz krótkich funkcji;
- rozumieć różnicę między obiektem iterowalnym, iteratorem i generatorem;
- korzystać z `iter()`, `next()`, `yield`, `sum()`, `any()` i `all()`;
- przygotować raport ocen z pliku CSV, kontrolując niepoprawne dane.

---

## 1. Przypomnienie — kolekcja obiektów

W poprzedniej lekcji utworzyliśmy modele danych. Teraz wyobraź sobie tabelę ze szkolnymi ocenami. Każdy wiersz opisuje ucznia, przedmiot i ocenę. W programie jeden wiersz reprezentuje jeden obiekt; wiele wierszy to lista obiektów.

```python-run
from dataclasses import dataclass

@dataclass(frozen=True)
class Ocena:
    uczen: str
    przedmiot: str
    wartosc: int

oceny = [Ocena("Ola", "Matematyka", 5),
         Ocena("Jan", "Informatyka", 4),
         Ocena("Ola", "Informatyka", 6)]

for wpis in oceny:
    print(wpis.uczen, wpis.wartosc)
```

**Wynik:**

```text
Ola 5
Jan 4
Ola 6
```

Przetwarzanie danych zaczyna się od pytania, co chcemy uzyskać. Lista jest materiałem wejściowym. Możemy z niej otrzymać inną listę, pojedynczą liczbę, zbiór, raport albo kolejne wyniki przetwarzane po jednym.

## 2. Cztery podstawowe operacje na danych

| Czynność | Pytanie, które rozwiązujemy | Przykład |
|---|---|---|
| Filtrowanie | Które elementy spełniają warunek? | Oceny co najmniej 5. |
| Przekształcanie | Jaką nową wartość uzyskać z każdego elementu? | Napisy zawierające nazwę przedmiotu. |
| Sortowanie | W jakiej kolejności pokazać elementy? | Od najwyższej oceny. |
| Agregowanie | Jak podsumować wiele wartości? | Średnia ocen danego ucznia. |

Jedna operacja często przygotowuje dane dla następnej. Aby policzyć średnią ocen Oli, najpierw filtrujemy wpisy tej osoby, potem pobieramy same wartości ocen, a na końcu obliczamy średnią. Nie zaczynaj od pisania skomplikowanego jednowierszowego kodu. Najpierw ustal kolejne etapy.

## 3. Przekształcanie i filtrowanie zwykłą pętlą

```python-run
liczby = [2, 5, 6, 9]
kwadraty = []
for liczba in liczby:
    kwadraty.append(liczba ** 2)
print(kwadraty)

parzyste = []
for liczba in liczby:
    if liczba % 2 == 0:
        parzyste.append(liczba)
print(parzyste)
```

**Wynik:**

```text
[4, 25, 36, 81]
[2, 6]
```

Zwróć uwagę, że w pierwszej pętli liczba elementów nie zmieniła się. Każda liczba została przekształcona. W drugiej pętli część elementów odrzucono, ale wartości pozostałych są takie same. Oba wyniki zapisaliśmy jako nowe listy. Nie modyfikujemy listy, po której aktualnie przechodzimy — usuwanie z niej elementów w trakcie iteracji mogłoby prowadzić do pomijania niektórych danych.

## 4. Wyrażenia składane list — list comprehension

Python umożliwia krótszy zapis pętli, która wypełnia nową listę. Najpierw przyjrzyjmy się przekształceniu bez warunku:

```python-run
liczby = [2, 5, 6, 9]
kwadraty = [liczba ** 2 for liczba in liczby]
print(kwadraty)
```

**Wynik:** `[4, 25, 36, 81]`.

Czytaj wyrażenie od środka: dla każdej `liczba` z kolekcji `liczby`, umieść w wyniku `liczba ** 2`. Nawiasy kwadratowe oznaczają, że powstaje lista.

Dodajmy filtr:

```python-run
liczby = [2, 5, 6, 9]
parzyste_kwadraty = [n ** 2 for n in liczby if n % 2 == 0]
print(parzyste_kwadraty)
```

**Wynik:** `[4, 36]`.

| n | Czy parzysta? | Czy dopisujemy wynik? |
|---|---|---|
| 2 | Tak | 4 |
| 5 | Nie | Nie |
| 6 | Tak | 36 |
| 9 | Nie | Nie |

Warunek na końcu decyduje, które elementy zostaną przetworzone. Jeśli chcesz zmienić każdy element w zależności od warunku, zastosuj warunkowe wyrażenie na początku:

```python-run
liczby = [2, 5, 6, 9]
etykiety = ["parzysta" if n % 2 == 0 else "nieparzysta" for n in liczby]
print(etykiety)
```

W tej wersji długość wyniku wynosi cztery. `if ... else ...` nie odrzuca elementu, tylko wybiera wartość, która trafi do listy.

**Zasada czytelności:** jeśli musisz obsłużyć błędy, kilka zagnieżdżonych warunków albo wykonać wiele działań dla jednego elementu, zwykła pętla jest często lepsza. Krótszy kod nie zawsze jest bardziej zrozumiały.

## 5. Filtrowanie obiektów

```python-run
from dataclasses import dataclass

@dataclass(frozen=True)
class Ocena:
    uczen: str
    wartosc: int

oceny = [Ocena("Ola", 5), Ocena("Jan", 4), Ocena("Ola", 6)]
oli = [o.wartosc for o in oceny if o.uczen == "Ola"]
print(oli)
print(sum(oli) / len(oli))
```

**Wynik:**

```text
[5, 6]
5.5
```

Wynik nie zawiera obiektów Ocena, tylko same liczby, bo wyrażeniem przed pętlą jest `o.wartosc`. Gdybyśmy napisali `[o for o in oceny if o.uczen == "Ola"]`, lista zawierałaby całe obiekty.

W prawdziwym raporcie uczeń może jeszcze nie mieć żadnej oceny. Dzielenie przez długość pustej listy wywoła `ZeroDivisionError`. Możemy jawnie przyjąć, że funkcja zwraca `None`, gdy nie ma czego uśredniać:

```python-run
def srednia(liczby):
    if not liczby:
        return None
    return sum(liczby) / len(liczby)

print(srednia([4, 5]))
print(srednia([]))
```

**Wynik:** `4.5` i `None`. Brak danych nie jest tym samym co średnia równa zero.

## 6. Zbiory i słowniki składane

Zbiór przechowuje unikalne, hashowalne elementy. Przydaje się, gdy chcemy poznać różne nazwy przedmiotów. Nie oczekuj od zbioru konkretnej kolejności — jeśli wynik ma być przewidywalny, posortuj go.

```python-run
przedmioty = ["matematyka", "informatyka", "matematyka"]
unikalne = {p for p in przedmioty}
print(sorted(unikalne))
print(len(unikalne))
```

**Wynik:**

```text
['informatyka', 'matematyka']
2
```

Słownik składany zawiera zarówno klucz, jak i wartość oddzielone dwukropkiem.

```python-run
liczby = [1, 2, 3]
kwadraty = {n: n ** 2 for n in liczby}
print(kwadraty)
```

**Wynik:** `{1: 1, 2: 4, 3: 9}`.

Co gdy powtórzy się klucz? Słownik zachowa ostatnią przypisaną wartość. Dlatego nie wolno w ten sposób grupować wielu ocen tego samego ucznia, jeżeli każda powinna zostać zachowana. Słownik `{uczen: ocena}` nadpisywałby poprzednie oceny. Później nauczymy się budować słownik list.

## 7. Sortowanie — `sorted()` i `.sort()`

Funkcja `sorted()` przyjmuje dane iterowalne i zwraca nową listę. Metoda `.sort()` modyfikuje istniejącą listę i zwraca `None`.

```python-run
liczby = [6, 2, 5]
rosnaco = sorted(liczby)
print(liczby)
print(rosnaco)
wynik = liczby.sort(reverse=True)
print(liczby)
print(wynik)
```

**Wynik:**

```text
[6, 2, 5]
[2, 5, 6]
[6, 5, 2]
None
```

Wybierz `sorted()`, jeżeli chcesz zachować kolejność wejściową np. do innego raportu. Użyj metody `.sort()`, jeśli celowo zmieniasz kolejność konkretnej listy. Parametr `reverse=True` oznacza sortowanie malejące.

## 8. Klucz sortowania i funkcja `lambda`

Porównywanie liczb jest jednoznaczne, ale obiekt może mieć kilka pól. Po jakim polu sortować uczniów: po nazwisku, numerze, czy średniej?

```python-run
from dataclasses import dataclass

@dataclass
class Uczen:
    imie: str
    srednia: float

uczniowie = [Uczen("Ola", 4.8), Uczen("Jan", 4.3), Uczen("Ewa", 4.8)]

def klucz(uczen):
    return uczen.srednia

for u in sorted(uczniowie, key=klucz, reverse=True):
    print(u.imie, u.srednia)
```

**Wynik:**

```text
Ola 4.8
Ewa 4.8
Jan 4.3
```

Do argumentu `key` przekazaliśmy funkcję — bez nawiasów — którą sortowanie wywoła z każdym obiektem. Python porównuje zwrócone klucze, a nie próbuje porównywać całych obiektów.

Funkcję `klucz` można zastąpić krótką funkcją anonimową:

```python-run
uczniowie = [("Ola", 4.8), ("Jan", 4.3), ("Ewa", 4.8)]
print(sorted(uczniowie, key=lambda u: u[1], reverse=True))
print(sorted(uczniowie, key=lambda u: (-u[1], u[0])))
```

**Wynik:**

```text
[('Ola', 4.8), ('Ewa', 4.8), ('Jan', 4.3)]
[('Ewa', 4.8), ('Ola', 4.8), ('Jan', 4.3)]
```

`lambda u: u[1]` oznacza funkcję otrzymującą jeden argument, której wynikiem jest drugie pole krotki. Krotka `(-u[1], u[0])` daje klucz złożony: najpierw malejąca średnia (przez znak minus), a przy równych średnich rosnące imię. Sortowanie jest stabilne — jeśli klucze są równe, wcześniejsza kolejność zostaje zachowana. Nie odwracaj całego klucza przez `reverse=True`, jeśli tylko jedno pole ma być malejące.

## 9. Liczenie i grupowanie danych

### 9.1. Ręczne liczenie wystąpień

```python-run
oceny = [5, 4, 5, 6, 4, 5]
licznik = {}
for ocena in oceny:
    licznik[ocena] = licznik.get(ocena, 0) + 1
print(licznik)
```

`get(ocena, 0)` zwraca dotychczasową liczbę wystąpień albo zero, jeśli klucza jeszcze nie ma. Następnie dodajemy jeden i zapisujemy nową wartość.

### 9.2. Counter

```python-run
from collections import Counter

oceny = [5, 4, 5, 6, 4, 5]
licznik = Counter(oceny)
print(licznik[5])
print(licznik[1])
print(licznik.most_common(2))
```

**Wynik:**

```text
3
0
[(5, 3), (4, 2)]
```

`Counter` to specjalna kolekcja z modułu standardowego `collections`. Zlicza wystąpienia hashowalnych elementów. Metoda `most_common(2)` zwraca dwie najczęstsze wartości wraz z liczbami wystąpień.

### 9.3. Grupowanie do list

```python-run
from collections import defaultdict

wpisy = [("Ola", 5), ("Jan", 4), ("Ola", 6)]
grupy = defaultdict(list)

for uczen, ocena in wpisy:
    grupy[uczen].append(ocena)

for uczen, wartosci in sorted(grupy.items()):
    print(uczen, wartosci, sum(wartosci) / len(wartosci))
```

**Wynik:**

```text
Jan [4] 4.0
Ola [5, 6] 5.5
```

`defaultdict(list)` tworzy nową pustą listę dla nieistniejącego klucza w chwili odczytu przez nawiasy kwadratowe. Każdy uczeń otrzymuje własną listę. `default_factory` z poprzedniej lekcji działa na podobnej zasadzie, ale tu nowa lista powstaje dla klucza, a nie pola nowej instancji.

Warto zauważyć, że samo sprawdzenie `grupy["Nieznany"]` utworzy pusty wpis; jeśli chcemy tylko odczytać istniejące wartości bez modyfikacji, używamy np. `grupy.get("Nieznany")`.

## 10. Czym właściwie jest iterator?

Pętla `for` potrafi przejść po liście, napisie, krotce, zbiorze czy pliku. Wspólną cechą tych obiektów jest możliwość uzyskiwania kolejnych elementów. Obiekt, po którym można iterować, nazywamy **iterowalnym** (*iterable*). Iterator natomiast pamięta, gdzie aktualnie znajduje się przechodzenie przez dane.

```python-run
liczby = [10, 20, 30]
it = iter(liczby)
print(next(it))
print(next(it))
print(next(it))
try:
    print(next(it))
except StopIteration:
    print("Koniec danych")
```

**Wynik:**

```text
10
20
30
Koniec danych
```

| Etap | Element zwrócony przez next() | Co pozostało? |
|---|---|---|
| start | — | 10, 20, 30 |
| pierwszy | 10 | 20, 30 |
| drugi | 20 | 30 |
| trzeci | 30 | nic |
| czwarty | wyjątek StopIteration | nic |

Pętla `for` w uproszczeniu pobiera iterator i wywołuje `next()` do chwili, gdy iterator zgłosi `StopIteration`. Dzięki temu nie musimy ręcznie używać wyjątku w każdej pętli.

Lista jest wielokrotnego użytku: utworzenie `iter(liczby)` drugi raz daje nowy iterator. Jednak użyty już iterator nie cofnie się sam na początek.

```python-run
dane = [1, 2, 3]
it = iter(dane)
print(list(it))
print(list(it))
print(list(dane))
```

**Wynik:**

```text
[1, 2, 3]
[]
[1, 2, 3]
```

## 11. Generator — dane produkowane na żądanie

Jeśli potrzebujemy miliona kwadratów liczb, tworzenie listy wszystkich wyników od razu może zużywać sporo pamięci. Czasem wystarczy otrzymywać kolejne wyniki wtedy, gdy ich potrzebujemy.

```python-run
g = (n ** 2 for n in range(1, 5))
print(next(g))
print(next(g))
print(list(g))
print(list(g))
```

**Wynik:**

```text
1
4
[9, 16]
[]
```

Zwróć uwagę na okrągłe nawiasy zamiast kwadratowych. Powstaje wyrażenie generatorowe. Jest to iterator, który oblicza kolejne wartości na żądanie. `list(g)` zużywa pozostałe elementy generatora i tworzy listę.

Można obliczyć sumę bez zapisywania wartości w osobnej liście:

```python-run
suma = sum(n ** 2 for n in range(1, 6))
print(suma)
```

**Wynik:** `55`.

Generator nie jest automatycznie szybszy w każdej sytuacji. Jeśli potrzebujesz wielokrotnie przeglądać te same dane lub odczytywać elementy po indeksie, lista może być odpowiedniejsza. Generator nie daje automatycznie dostępu przez indeks ani długości `len(g)`.

## 12. Funkcja generatorowa i `yield`

```python-run
def odliczaj(start):
    while start > 0:
        yield start
        start -= 1

g = odliczaj(3)
print(next(g))
print(next(g))
print(next(g))
print(list(g))
```

**Wynik:**

```text
3
2
1
[]
```

Gdy funkcja zawiera `yield`, jej wywołanie tworzy generator. Nie wykonuje od razu całego ciała. Pierwsze `next(g)` rozpoczyna wykonywanie aż do `yield start`, który zwraca wartość i wstrzymuje funkcję. Kolejne `next(g)` wznawia ją tuż po tym miejscu: zmniejsza licznik i wraca do warunku pętli. Kiedy funkcja się zakończy, generator zgłasza `StopIteration`.

`return` kończy funkcję; `yield` przekazuje wartość i pozwala później wznowić wykonanie. Zobacz, jak można śledzić tę różnicę:

```python-run
def pokaz():
    print("Przed pierwszym yield")
    yield 10
    print("Po pierwszym yield")
    yield 20
    print("Koniec")

g = pokaz()
print("Generator utworzony")
print(next(g))
print(next(g))
print(list(g))
```

**Wynik:**

```text
Generator utworzony
Przed pierwszym yield
10
Po pierwszym yield
20
Koniec
[]
```

Generator może też zawierać warunek. Gdy przeglądamy duży plik, interesujące wiersze możemy przekazywać kolejno przez `yield`. Ważne, żeby odczyt pliku odbywał się wewnątrz odpowiednio zarządzanego `with` i żeby generator nie został użyty po zamknięciu pliku, od którego zależy.

## 13. any, all, min, max i enumerate

```python-run
liczby = [3, 5, 6]
print(any(n > 5 for n in liczby))
print(all(n > 5 for n in liczby))
print(min(liczby), max(liczby))
for numer, n in enumerate(liczby, start=1):
    print(numer, n)
```

**Wynik:**

```text
True
False
3 6
1 3
2 5
3 6
```

`any()` sprawdza, czy przynajmniej jedna wartość jest prawdziwa. `all()` sprawdza, czy wszystkie są prawdziwe. Obie funkcje mogą zakończyć iterację wcześniej, gdy znają odpowiedź. Dla pustej kolekcji `any([])` zwraca False, a `all([])` zwraca True (nie ma elementu łamiącego warunek). Jeśli wymagamy przynajmniej jednego wpisu, sprawdźmy dodatkowo, czy kolekcja nie jest pusta.

`min()` i `max()` nie mają domyślnego wyniku na pustych danych, chyba że podamy parametr `default`. Funkcja `enumerate()` dostarcza jednocześnie numer i wartość elementu, bez konieczności ręcznego licznika.

## 14. Projekt główny — raport z ocen szkolnych

### Wymagania projektu

W pliku CSV znajdują się wpisy uczniów oznaczonych unikalnymi identyfikatorami. Każdy wpis zawiera identyfikator, przedmiot i ocenę. Jedna osoba może występować wiele razy. Program ma:

1. Wczytać CSV i zweryfikować każdy wiersz.
2. Zgłosić błąd z numerem wiersza, jeśli ocena lub pola są niepoprawne.
3. Policzyć średnią dla każdego ucznia.
4. Posortować raport malejąco według średniej, a przy remisie rosnąco według identyfikatora.
5. Pokazać liczbę wystąpień poszczególnych ocen.
6. Zapis danych pozostawić bez zmian.

| Plik | Odpowiedzialność |
|---|---|
| `model.py` | Jeden poprawny wpis oceny. |
| `odczyt.py` | Konwersja wierszy CSV na obiekty za pomocą generatora. |
| `raport.py` | Grupowanie i liczenie danych, bez komunikacji z użytkownikiem. |
| `main.py` | Wczytanie i prezentacja raportu. |
| `testy.py` | Sprawdzenie także przypadków pustych i błędnych. |
| `oceny.csv` | Dane demonstracyjne, nie prawdziwe dane uczniów. |

### 14.1. model.py

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Ocena:
    uczen: str
    przedmiot: str
    wartosc: int

    def __post_init__(self):
        if not isinstance(self.uczen, str) or not self.uczen.strip():
            raise ValueError("Brak identyfikatora ucznia.")
        if not isinstance(self.przedmiot, str) or not self.przedmiot.strip():
            raise ValueError("Brak przedmiotu.")
        if type(self.wartosc) is not int or not 1 <= self.wartosc <= 6:
            raise ValueError("Ocena musi być liczbą całkowitą od 1 do 6.")
```

Model sprawdza zasady niezależnie od źródła danych. Gdy ktoś utworzy instancję bez pliku CSV, nadal otrzyma poprawny wpis albo wyjątek.

### 14.2. odczyt.py

```python
import csv
from model import Ocena

def wczytaj_oceny(sciezka):
    with open(sciezka, encoding="utf-8-sig", newline="") as plik:
        czytnik = csv.DictReader(plik)
        if czytnik.fieldnames != ["uczen", "przedmiot", "ocena"]:
            raise ValueError("Oczekiwano nagłówka: uczen,przedmiot,ocena")
        for wiersz in czytnik:
            try:
                if None in wiersz or any(v is None for v in wiersz.values()):
                    raise ValueError("Niepoprawna liczba kolumn.")
                wpis = Ocena(
                    wiersz["uczen"].strip(),
                    wiersz["przedmiot"].strip(),
                    int(wiersz["ocena"])
                )
            except ValueError as blad:
                raise ValueError(f"Wiersz {czytnik.line_num}: {blad}") from blad
            yield wpis
```

`csv.DictReader` sam przetwarza kolejne wiersze na słowniki, a my tworzymy z nich obiekty. Nagłówek jest sprawdzany dokładnie — zła nazwa kolumny nie może przejść niezauważona. Dzięki `yield` nie musimy tworzyć pośredniej listy przy odczycie.

`raise ... from blad` wskazuje pierwotny wyjątek jako przyczynę, co ułatwia debugowanie. Numer `line_num` oznacza liczbę odczytanych linii fizycznych; przy polu wielowierszowym jest to linia kończąca dany odczyt. W tej lekcji przyjmujemy proste wiersze jednowierszowe.

### 14.3. raport.py

```python
from collections import Counter, defaultdict

def raport_uczniow(wpisy):
    grupy = defaultdict(list)
    for wpis in wpisy:
        grupy[wpis.uczen].append(wpis.wartosc)

    wynik = [(uczen, sum(oceny) / len(oceny), len(oceny))
             for uczen, oceny in grupy.items()]
    return sorted(wynik, key=lambda w: (-w[1], w[0]))

def rozklad_ocen(wpisy):
    return Counter(wpis.wartosc for wpis in wpisy)
```

Raport zwraca krotki (identyfikator, średnia, liczba ocen). Grupowanie jest niezależne od kolejności wierszy. Sortowanie złożonym kluczem gwarantuje deterministyczną kolejność przy remisie. Pusty zbiór wpisów daje pusty raport i pusty Counter zamiast błędu dzielenia przez zero.

### 14.4. main.py

```python
from pathlib import Path
from odczyt import wczytaj_oceny
from raport import raport_uczniow, rozklad_ocen

def main():
    sciezka = Path(__file__).with_name("oceny.csv")
    try:
        # Dwa raporty będą czytały dane; jednorazowy generator
        # zamieniamy na listę i sprawdzamy cały plik przed drukowaniem.
        wpisy = list(wczytaj_oceny(sciezka))
    except (OSError, ValueError) as blad:
        print(f"Nie można przygotować raportu: {blad}")
        return

    if not wpisy:
        print("Brak ocen.")
        return
    print("Raport uczniów:")
    for uczen, srednia, liczba in raport_uczniow(wpisy):
        print(f"{uczen}: {srednia:.2f} ({liczba} ocen)")

    print("Rozkład ocen:")
    for ocena, liczba in sorted(rozklad_ocen(wpisy).items()):
        print(f"{ocena}: {liczba}")

if __name__ == "__main__":
    main()
```

Dlaczego w tym miejscu używamy listy, chociaż przed chwilą poznaliśmy generatory? Funkcje raportujące przechodzą po danych dwukrotnie, a chcemy potwierdzić poprawność całego pliku przed wyświetleniem raportu. Dla niewielkiego szkolnego zestawu jest to uzasadnione. Dla ogromnych zbiorów lepiej obliczyć oba zestawienia w jednym przebiegu, bez przechowywania wszystkich wpisów.

Plik `oceny.csv`:

```csv
uczen,przedmiot,ocena
U01,Matematyka,5
U02,Informatyka,4
U01,Informatyka,6
U03,Matematyka,5
U02,Matematyka,6
```

**Wynik:**

```text
Raport uczniów:
U01: 5.50 (2 ocen)
U02: 5.00 (2 ocen)
U03: 5.00 (1 ocen)
Rozkład ocen:
4: 1
5: 2
6: 2
```

### 14.5. testy.py

```python
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from model import Ocena
from odczyt import wczytaj_oceny
from raport import raport_uczniow, rozklad_ocen

class TestRaport(unittest.TestCase):
    def test_sortowanie_i_grupowanie(self):
        dane = [Ocena("B", "Mat", 5), Ocena("A", "Mat", 4),
                Ocena("A", "Info", 6), Ocena("C", "Mat", 6)]
        self.assertEqual(raport_uczniow(dane),
                         [("C", 6.0, 1), ("A", 5.0, 2), ("B", 5.0, 1)])
        self.assertEqual(rozklad_ocen(dane), {4: 1, 5: 1, 6: 2})

    def test_brak_danych(self):
        self.assertEqual(raport_uczniow([]), [])
        self.assertEqual(rozklad_ocen([]), {})

    def test_odczyt(self):
        with TemporaryDirectory() as katalog:
            plik = Path(katalog) / "oceny.csv"
            plik.write_text("uczen,przedmiot,ocena\nU1,Mat,5\n", encoding="utf-8")
            self.assertEqual(list(wczytaj_oceny(plik)), [Ocena("U1", "Mat", 5)])

    def test_bledny_wiersz(self):
        with TemporaryDirectory() as katalog:
            plik = Path(katalog) / "oceny.csv"
            plik.write_text("uczen,przedmiot,ocena\nU1,Mat,8\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Wiersz 2"):
                list(wczytaj_oceny(plik))

    def test_brak_pola(self):
        with TemporaryDirectory() as katalog:
            plik = Path(katalog) / "oceny.csv"
            plik.write_text("uczen,przedmiot,ocena\nU1,Mat\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                list(wczytaj_oceny(plik))

if __name__ == "__main__":
    unittest.main()
```

Uruchom `python main.py` oraz `python testy.py`. Test z błędnym CSV musi **zużyć generator** przez `list()`, ponieważ samo wywołanie `wczytaj_oceny(plik)` jeszcze nie otwiera pliku. Katalog tymczasowy pozwala bezpiecznie sprawdzić różne pliki bez modyfikowania danych demonstracyjnych.

## 15. Typowe błędy początkujących

### Błąd A — zbyt złożone wyrażenie składane
Jeśli fragment zawiera kilka pętli, warunków i konwersji, rozbij go na kroki. Wyrażenie ma ułatwiać czytanie, nie być zagadką.

### Błąd B — mylenie sortowania z przypisaniem
```python
liczby = [3, 1]
wynik = liczby.sort()
print(wynik[0])
```
Metoda zwraca None, więc próba indeksowania wyniku jest błędem. Użyj `sorted(liczby)` lub odczytuj listę po sortowaniu.

### Błąd C — dwukrotne użycie zużytego generatora
```python
g = (n for n in range(3))
print(sum(g))
print(max(g))
```
Po pierwszej operacji generator jest pusty. Stwórz nowy generator lub zbierz wartości do listy, jeśli potrzebujesz kilku przebiegów.

### Błąd D — mylenie filtrowania z przekształcaniem
`[n for n in liczby if n > 0]` odrzuca liczby niedodatnie. `[n if n > 0 else 0 for n in liczby]` zamienia wartości niedodatnie na zero, ale niczego nie odrzuca.

### Błąd E — grupowanie do pojedynczej wartości
Słownik z jednym kluczem na ucznia nie przechowa wielu ocen, jeśli bezpośrednio przypisujesz liczbę. Zbuduj słownik list albo licz od razu sumę i liczbę ocen.

### Błąd F — ignorowanie braku danych
Średnia pustego zbioru nie jest zerem. Ustal i udokumentuj sposób reprezentowania braku wyniku.

---

## 16. Zadania do samodzielnego wykonania

### Zadanie 1 — kwadraty (łatwe)
Z listy liczb od 1 do 10 utwórz listę kwadratów. Rozwiąż zadanie zwykłą pętlą i wyrażeniem składanym. Porównaj wyniki.

### Zadanie 2 — wybór liczb (łatwe)
Z listy `[-2, 0, 5, -1, 7]` utwórz listę dodatnich liczb podwojonych. Wynik powinien zawierać tylko dwie wartości.

### Zadanie 3 — unikalne słowa (łatwe)
Z listy `["kot", "pies", "kot", "ryba"]` otrzymaj posortowaną listę unikalnych słów i słownik ich wystąpień.

### Zadanie 4 — sortowanie produktów (średnie)
Produkty mają nazwę i cenę w groszach. Posortuj listę krotek według ceny malejąco, a przy równych cenach alfabetycznie według nazwy.

### Zadanie 5 — średnia ocen (średnie)
Napisz funkcję zwracającą średnią wyłącznie ocen od 1 do 6, odrzucając inne liczby całkowite. Gdy brak poprawnych ocen, zwróć None. Zaznacz, że to świadomy filtr, a nie walidacja całej listy.

### Zadanie 6 — grupowanie temperatur (średnie)
Wpisy mają postać (miasto, temperatura). Zbuduj słownik list i oblicz średnią temperaturę dla każdego miasta. Użyj defaultdict.

### Zadanie 7 — iterator (średnie)
Utwórz iterator listy `[10, 20, 30, 40]`. Pobierz dwie wartości przez next(), pozostałe zamień na listę. Wykaż, że następna konwersja daje pustą listę.

### Zadanie 8 — generator parzystych (trudniejsze)
Napisz funkcję generatorową przyjmującą dodatnią granicę całkowitą i produkującą kolejne dodatnie liczby parzyste nie większe niż granica. Sprawdź granice 6, 7 oraz 1.

### Zadanie 9 — analiza słów (trudniejsze)
Z tekstu złożonego ze słów oddzielonych spacjami otrzymaj trzy najczęstsze słowa bez rozróżniania wielkości liter. Użyj Counter. Przy równych liczbach wystąpień sortuj alfabetycznie. Dla uproszczenia tekst nie zawiera interpunkcji.

### Zadanie 10 — raport zamówień (trudniejsze)
Wpis zamówienia ma kod produktu, liczbę sztuk i cenę jednostkową w groszach. Użyj dataclass i walidacji. W funkcji utwórz słownik łącznej wartości zakupów według kodu, a wynik posortuj malejąco według wartości i rosnąco według kodu. Przetestuj pustą listę i powtarzające się kody.

### Zadanie dodatkowe — szukanie pierwszego pasującego elementu
Napisz generator, który z napisów wybiera tylko te zaczynające się na `A` (bez rozróżniania wielkości liter). Użyj next(generator, None), aby uzyskać pierwszy pasujący napis. Wyjaśnij, dlaczego nie trzeba w tym przypadku budować całej listy.

---

## 17. Co wyświetli ten program?

### Pytanie 1
```python
liczby = [1, 2, 3, 4]
print([n * 2 for n in liczby if n % 2 == 0])
```

### Pytanie 2
```python
a = [3, 1, 2]
b = sorted(a)
print(a[0], b[0])
```

### Pytanie 3
```python
from collections import Counter
c = Counter("ababa")
print(c["a"], c["c"])
```

### Pytanie 4
```python
it = iter([1, 2, 3])
print(next(it))
print(list(it))
```

### Pytanie 5
```python
def licz():
    yield 4
    yield 5
g = licz()
print(sum(g))
print(list(g))
```

### Pytanie 6
```python
print(any(n > 3 for n in [1, 2, 3]))
print(all(n > 3 for n in []))
```

---

## 18. Rozwiązania zadań — zajrzyj dopiero po własnej próbie

### Rozwiązanie 1
```python-run
a = []
for n in range(1, 11):
    a.append(n ** 2)
b = [n ** 2 for n in range(1, 11)]
assert a == b
print(b)
```
`range(1, 11)` nie zawiera liczby 11, więc otrzymujemy dokładnie dziesięć kwadratów.

### Rozwiązanie 2
```python-run
liczby = [-2, 0, 5, -1, 7]
wynik = [n * 2 for n in liczby if n > 0]
assert wynik == [10, 14]
print(wynik)
```
Filtr jest zastosowany przed zapisaniem podwojonej wartości. Zero nie jest liczbą dodatnią.

### Rozwiązanie 3
```python-run
from collections import Counter
slowa = ["kot", "pies", "kot", "ryba"]
print(sorted(set(slowa)))
print(dict(Counter(slowa)))
```
Zbiór eliminuje powtórzenia, ale nie przechowuje liczby wystąpień. Counter daje drugi potrzebny wynik.

### Rozwiązanie 4
```python-run
produkty = [("Zeszyt", 450), ("Pióro", 600), ("Długopis", 600)]
wynik = sorted(produkty, key=lambda p: (-p[1], p[0]))
assert wynik == [("Długopis", 600), ("Pióro", 600), ("Zeszyt", 450)]
print(wynik)
```
Wysoka cena daje małą liczbę po zmianie znaku. Przy takim samym pierwszym kluczu Python porównuje drugą część krotki.

### Rozwiązanie 5
```python-run
def srednia(oceny):
    poprawne = [o for o in oceny if type(o) is int and 1 <= o <= 6]
    return sum(poprawne) / len(poprawne) if poprawne else None

print(srednia([2, 99, 6]))
print(srednia([0, 7]))
assert srednia([2, 99, 6]) == 4.0
assert srednia([0, 7]) is None
```
Dane niepoprawne są świadomie pomijane, zgodnie z wymaganiem tego zadania. W projekcie CSV wybraliśmy inną politykę — odrzucenie całego raportu.

### Rozwiązanie 6
```python-run
from collections import defaultdict

dane = [("Kraków", 12), ("Sosnowiec", 10), ("Kraków", 16)]
grupy = defaultdict(list)
for miasto, t in dane:
    grupy[miasto].append(t)
srednie = {m: sum(t) / len(t) for m, t in grupy.items()}
assert srednie["Kraków"] == 14
print(srednie)
```
W słowniku grup każdy klucz ma własną listę. Dopiero po zebraniu pomiarów obliczamy średnią.

### Rozwiązanie 7
```python-run
it = iter([10, 20, 30, 40])
print(next(it))
print(next(it))
print(list(it))
print(list(it))
```
Dwa pierwsze elementy zostały już zużyte. Pierwsze list() pobierze tylko resztę, drugie nie otrzyma już niczego.

### Rozwiązanie 8
```python-run
def parzyste(granica):
    if type(granica) is not int or granica <= 0:
        raise ValueError("Podaj dodatnią liczbę całkowitą.")
    for n in range(2, granica + 1, 2):
        yield n

assert list(parzyste(6)) == [2, 4, 6]
assert list(parzyste(7)) == [2, 4, 6]
assert list(parzyste(1)) == []
try:
    list(parzyste(0))
except ValueError as blad:
    print(blad)
print(list(parzyste(7)))
```
Krok 2 generuje tylko parzyste liczby. Warunek i ciało generatora wykonają się dopiero w trakcie iteracji.

### Rozwiązanie 9
```python-run
from collections import Counter

tekst = "Kot pies kot Ryba pies kot"
licznik = Counter(tekst.casefold().split())
wynik = sorted(licznik.items(), key=lambda p: (-p[1], p[0]))[:3]
assert wynik == [("kot", 3), ("pies", 2), ("ryba", 1)]
print(wynik)
```
Normalizacja poprzedza zliczanie. W rzeczywistym tekście trzeba świadomie ustalić także sposób traktowania interpunkcji.

### Rozwiązanie 10
```python-run
from dataclasses import dataclass
from collections import defaultdict

@dataclass(frozen=True)
class Zamowienie:
    kod: str
    sztuki: int
    cena: int

    def __post_init__(self):
        if not self.kod.strip() or type(self.sztuki) is not int or self.sztuki <= 0:
            raise ValueError("Niepoprawny kod lub ilość.")
        if type(self.cena) is not int or self.cena < 0:
            raise ValueError("Błędna cena.")

def raport(wpisy):
    sumy = defaultdict(int)
    for w in wpisy:
        sumy[w.kod] += w.sztuki * w.cena
    return sorted(sumy.items(), key=lambda p: (-p[1], p[0]))

dane = [Zamowienie("A", 2, 100), Zamowienie("B", 1, 500),
        Zamowienie("A", 3, 100)]
assert raport(dane) == [("A", 500), ("B", 500)]
assert raport([]) == []
print(raport(dane))
```
Do grupowania wystarcza suma wartości. Nie musimy przechowywać osobnej listy zamówień, jeśli celem jest wyłącznie raport sum.

### Rozwiązanie dodatkowe
```python-run
def pasujace(napisy):
    for napis in napisy:
        if napis.casefold().startswith("a"):
            yield napis

print(next(pasujace(["Ola", "Adam", "Ania"]), None))
print(next(pasujace(["Ola"]), None))
```
Generator kończy przetwarzanie na pierwszej potrzebnej wartości, nie produkując całej listy. Parametr domyślny next() zapobiega wyjątkom przy braku pasującego elementu.

## 19. Odpowiedzi do pytań „Co wyświetli program?”

| Pytanie | Wynik | Dlaczego? |
|---|---|---|
| 1 | `[4, 8]` | Wybrano 2 i 4, podwojono. |
| 2 | `3 1` | sorted tworzy nową listę. |
| 3 | `3 0` | Litera a występuje trzy razy, c nie występuje. |
| 4 | `1`, następnie `[2, 3]` | next zużywa pierwszy element. |
| 5 | `9`, następnie `[]` | sum przeszła przez cały generator. |
| 6 | `False`, następnie `True` | Brak wartości większej od 3; pusta kolekcja nie zawiera kontrprzykładu dla all. |

## 20. Słowniczek

| Pojęcie | Znaczenie |
|---|---|
| Filtr | Wybiera elementy według warunku. |
| Przekształcenie | Wyznacza nową wartość z elementu. |
| Agregacja | Podsumowuje wiele wartości. |
| List comprehension | Wyrażenie budujące listę. |
| `lambda` | Krótka funkcja anonimowa o jednym wyrażeniu. |
| Klucz sortowania | Wartość używana do porównania elementów. |
| `Counter` | Kolekcja zliczająca wystąpienia. |
| `defaultdict` | Słownik tworzący wartość domyślną dla brakującego klucza. |
| Iterable | Obiekt, z którego można uzyskać iterator. |
| Iterator | Obiekt dostarczający kolejne wartości i pamiętający postęp. |
| Generator | Iterator tworzony przez funkcję z yield lub wyrażenie generatorowe. |
| `StopIteration` | Sygnał wyczerpania iteratora. |

## 21. Podsumowanie i dalszy plan

Najważniejsze jest dobranie operacji do celu programu, a nie mechaniczne skracanie pętli. Filtruj tylko potrzebne dane. Przekształcaj je w odpowiednią postać. Grupuj, jeżeli interesują Cię zestawienia według klucza. Użyj iteratora lub generatora, jeśli wystarcza Ci jeden przebieg i kolejne wartości na żądanie.

**Mini-sprawdzian bez notatek:** masz listę dataclasses reprezentujących książki z tytułem, autorem i liczbą stron. Wyświetl książki mające co najmniej 200 stron w kolejności od najkrótszej do najdłuższej. Policz liczbę książek każdego autora. Zastanów się, jak rozwiązać to zwykłymi pętlami i jak wyrażeniami składanymi.

W następnej, ostatniej lekcji poziomu II połączymy klasy, enkapsulację, dataclasses, pliki JSON, przetwarzanie danych i sprawdzanie programów w jeden projekt, którego poszczególne części będą miały wyraźne odpowiedzialności.
