# Python w praktyce — Poziom II — Lekcja 5 (15)

**Poziom:** średniozaawansowany — poziom II  
**Temat:** `dataclass` — wygodne modelowanie danych i upraszczanie klas  
**Czas:** około 60–90 minut (teoria i podstawowe ćwiczenia); projekt i trudniejsze zadania można rozłożyć na drugie spotkanie  
**Potrzebujesz:** Pythona 3.10 lub nowszego oraz edytora, np. Thonny lub Visual Studio Code.

> **Jak pracować z lekcją?** Najpierw zastanów się nad wynikiem gotowego przykładu. Następnie uruchom go i zmień jedną wartość. W zadaniach oraz pytaniach „Co wyświetli program?” kod nie ma przycisku uruchamiania. Rozwiązania znajdują się na końcu. Pliki projektu wieloplikowego uruchamiaj razem z paczki ZIP.

## Czego nauczysz się w tej lekcji?

- odróżniać klasę opisującą dane od klasy zarządzającej zachowaniem;
- tworzyć obiekty za pomocą dekoratora `@dataclass`;
- rozumieć, skąd powstają `__init__`, `__repr__` i porównanie obiektów;
- określać wartości domyślne i używać `field(default_factory=...)`;
- sprawdzać dane w `__post_init__` i rozumieć ograniczenia adnotacji typów;
- stosować `frozen=True`, `replace()` oraz `asdict()`;
- zbudować mały katalog produktów, w którym model danych i zarządzanie kolekcją mają odrębne zadania.

---

## 1. Przypomnienie — klasa nadal jest klasą

Wiesz już, że klasa opisuje, jakie dane i działania mają obiekty. Instancja to konkretny obiekt, a `self` oznacza właśnie ten obiekt. W poprzedniej lekcji posługiwaliśmy się klasą bazową i klasami potomnymi. Teraz nie potrzebujemy dziedziczenia: chcemy przede wszystkim wygodnie zapisywać dane.

Wyobraź sobie formularz produktu w szkolnym sklepiku. Każdy produkt ma kod, nazwę i cenę w groszach. Dwa produkty mogą mieć tę samą cenę, ale inne kody. Jeden obiekt ma reprezentować jeden wypełniony formularz.

```python-run
class Produkt:
    def __init__(self, kod, nazwa, cena_grosze):
        self.kod = kod
        self.nazwa = nazwa
        self.cena_grosze = cena_grosze

p = Produkt("Z01", "Zeszyt", 450)
print(p.nazwa)
print(p.cena_grosze)
```

**Wynik:**

```text
Zeszyt
450
```

Trzy razy wykonaliśmy praktycznie to samo przypisanie. To nic złego. Problem pojawia się, gdy mamy kilkanaście pól i wiele podobnych klas. Łatwo wówczas pominąć jedno pole podczas pisania konstruktora. Czy możemy opisać, **jakie pola ma mieć obiekt**, a typowe czynności pozostawić Pythonowi?

## 2. Pierwsza klasa danych

Moduł `dataclasses` należy do biblioteki standardowej Pythona. Nie trzeba instalować dodatkowej paczki. Importujemy dekorator `dataclass` i zapisujemy go nad definicją klasy.

```python-run
from dataclasses import dataclass

@dataclass
class Produkt:
    kod: str
    nazwa: str
    cena_grosze: int

p = Produkt("Z01", "Zeszyt", 450)
print(p)
print(p.nazwa)
```

**Wynik:**

```text
Produkt(kod='Z01', nazwa='Zeszyt', cena_grosze=450)
Zeszyt
```

### Analiza linijka po linijce

| Fragment | Co oznacza? |
|---|---|
| `from dataclasses import dataclass` | Pobieramy gotowy dekorator. |
| `@dataclass` | Dekorator uzupełni klasę o typowe metody związane z jej polami. |
| `class Produkt:` | Nadal definiujemy zwykłą klasę Pythona. |
| `kod: str` | Deklarujemy pole o nazwie kod i opisujemy oczekiwany typ. |
| `cena_grosze: int` | Cena ma być reprezentowana liczbą całkowitą. |
| `Produkt("Z01", "Zeszyt", 450)` | Tworzymy nową instancję z podanymi argumentami. |

Dekorator działa po utworzeniu definicji klasy. W typowej sytuacji generuje za nas metodę inicjalizującą, reprezentację tekstową i metodę porównującą wartości pól. Nie zmienia jednak obiektu w słownik i nie tworzy automatycznie bazy danych.

Co stałoby się bez dekoratora? Sam zapis `kod: str` nie zapewnia tworzenia obiektów z argumentami. Adnotacja nie jest przypisaniem wartości. To dekorator wykorzystuje takie deklaracje i buduje na ich podstawie potrzebne metody.

## 3. Nazwy pól i argumenty nazwane

Argumenty pozycyjne są wygodne, gdy jest ich niewiele. Jeśli w jednej klasie występują np. trzy napisy, przypadkowa zamiana dwóch z nich może nie wywołać wyjątku. Argumenty nazwane sprawiają, że intencja jest widoczna.

```python-run
from dataclasses import dataclass

@dataclass
class Uczen:
    imie: str
    nazwisko: str
    klasa: str

uczen = Uczen(nazwisko="Kowalska", klasa="2A", imie="Ola")
print(uczen.imie, uczen.nazwisko, uczen.klasa)
```

**Wynik:** `Ola Kowalska 2A`.

Kolejność argumentów nazwanych nie musi odpowiadać kolejności pól w definicji. Wiązanie odbywa się po nazwie. Program nie musi zgadywać, które z trzech słów oznacza imię. Za to argument o nazwie, której konstruktor nie zna, wywoła `TypeError`.

## 4. Domyślne wartości

W przypadku kontaktu nie zawsze znamy adres e-mail. Wartość domyślna pozwala pominąć argument, gdy tworzymy obiekt.

```python-run
from dataclasses import dataclass

@dataclass
class Kontakt:
    imie: str
    telefon: str
    email: str = ""

a = Kontakt("Ola", "123")
b = Kontakt("Jan", "456", email="jan@example.com")
print(repr(a.email))
print(b.email)
```

**Wynik:**

```text
''
jan@example.com
```

Pusty napis oznacza w tym modelu brak adresu. W innych programach można użyć `None` — ważne, by wszędzie w projekcie obowiązywała ta sama konwencja.

Pola wymagane umieszczamy przed polami z wartością domyślną. Python nie może utworzyć zwykłego konstruktora z wymaganym argumentem pozycyjnym po argumencie opcjonalnym.

## 5. Równość obiektów a ich tożsamość

Dwie identycznie wypełnione kartki to nadal dwie osobne kartki. Ich treść może być taka sama, mimo że nie są jednym przedmiotem.

```python-run
from dataclasses import dataclass

@dataclass
class Punkt:
    x: int
    y: int

a = Punkt(2, 3)
b = Punkt(2, 3)
c = a
print(a == b)
print(a is b)
print(a is c)
b.y = 5
print(a == b)
```

**Wynik:**

```text
True
False
True
False
```

`==` korzysta z porównania wartości pól wygenerowanego przez dekorator. `is` sprawdza, czy dwie nazwy wskazują dokładnie na ten sam obiekt. Zmiana `b.y` nie zmieniła `a.y`, bo to niezależne instancje. Gdybyśmy zmienili `c.y`, zobaczylibyśmy tę zmianę również przez `a`.

Ważne: domyślne porównanie klas danych wymaga tego samego konkretnego typu. Dwa obiekty o takich samych polach należące do różnych klas nie muszą być równe. Nie traktuj też równości wszystkich pól jako biznesowej reguły „ten sam produkt”. W katalogu będziemy rozpoznawać produkt po kodzie.

## 6. Reprezentacja obiektu i metody

Klasa danych może mieć normalne metody. Dekorator nie zastępuje naszego rozumowania. Definiujemy zachowania samodzielnie.

```python-run
from dataclasses import dataclass

@dataclass
class Prostokat:
    szerokosc: int
    wysokosc: int

    @property
    def pole(self):
        return self.szerokosc * self.wysokosc

    def opis(self):
        return f"Prostokąt {self.szerokosc} × {self.wysokosc}"

p = Prostokat(3, 4)
print(p)
print(p.opis())
print(p.pole)
```

**Wynik:**

```text
Prostokat(szerokosc=3, wysokosc=4)
Prostokąt 3 × 4
12
```

Pierwszy tekst powstaje dzięki wygenerowanej metodzie `__repr__` (przydatnej w debugowaniu). Drugi pochodzi z naszej metody `opis()`, przeznaczonej dla użytkownika. Właściwość `pole` oblicza wartość na podstawie aktualnych boków. Nie ma potrzeby zapisywania trzeciego pola, które mogłoby przestać zgadzać się z wymiarami.

## 7. Pułapka listy — każdy uczeń potrzebuje własnej

Dwa obiekty mogą przechowywać niezależne listy ocen. Jeśli przez pomyłkę przypiszemy im tę samą listę, dopisanie oceny do jednej spowoduje zmianę widoczną w drugiej.

```python-run
wspolna_lista = []
a = wspolna_lista
b = wspolna_lista
a.append(5)
print(b)
```

**Wynik:** `[5]`. Problem nie dotyczy tylko dataclass — wynika z tego, jak działają obiekty i referencje.

Poniższy kod nie jest poprawny:

```python
from dataclasses import dataclass

@dataclass
class Uczen:
    imie: str
    oceny: list = []
```

Python odrzuci taką wartość domyślną listy podczas tworzenia klasy danych. Chcemy przecież otrzymywać **nową, pustą listę dla każdej instancji**. Użyjemy funkcji `field()` i przekażemy jej funkcję, która tę listę tworzy.

```python-run
from dataclasses import dataclass, field

@dataclass
class Uczen:
    imie: str
    oceny: list[int] = field(default_factory=list)

ola = Uczen("Ola")
jan = Uczen("Jan")
ola.oceny.append(5)
print(ola.oceny)
print(jan.oceny)
print(ola.oceny is jan.oceny)
```

**Wynik:**

```text
[5]
[]
False
```

### Dlaczego zapisujemy list bez nawiasów?

`default_factory=list` przekazuje funkcję, którą Python może wywołać później, podczas tworzenia obiektu. Gdybyśmy napisali `list()`, przekazalibyśmy wynik wywołania, czyli już istniejącą listę, a nie funkcję. Tak samo możemy użyć `default_factory=dict`, `default_factory=set` albo własnej funkcji bez argumentów. Gdy podamy listę bezpośrednio w konstruktorze, dataclass nie tworzy jej kopii — to odrębny problem, który można rozwiązać np. w `__post_init__`.

Adnotacja `list[int]` oznacza, że oczekujemy listy liczb całkowitych. Nie sprawdza automatycznie, czy lista rzeczywiście je zawiera.

## 8. Adnotacje typów nie są walidacją

To bardzo częste nieporozumienie. Python pozwala opisać typ, jednak sam dekorator dataclass nie wymusza go podczas przypisania.

```python-run
from dataclasses import dataclass

@dataclass
class Produkt:
    nazwa: str
    cena_grosze: int

p = Produkt("Zeszyt", "drogo")
print(p.cena_grosze)
print(type(p.cena_grosze).__name__)
```

**Wynik:** najpierw `drogo`, potem `str`.

To nie jest model, którego chcemy używać w sklepie. Adnotacja opisuje nasze oczekiwania i pomaga edytorowi oraz narzędziom do analizy kodu. Gdy dane pochodzą od użytkownika lub z pliku, nadal trzeba je sprawdzać.

## 9. Walidacja przy tworzeniu — `__post_init__`

Po wykonaniu wygenerowanego konstruktora Python wywoła metodę `__post_init__`, jeśli zdefiniowaliśmy ją w klasie.

```python-run
from dataclasses import dataclass

@dataclass
class Produkt:
    nazwa: str
    cena_grosze: int

    def __post_init__(self):
        if not isinstance(self.nazwa, str) or not self.nazwa.strip():
            raise ValueError("Nazwa nie może być pusta.")
        if type(self.cena_grosze) is not int or self.cena_grosze < 0:
            raise ValueError("Cena musi być nieujemną liczbą groszy.")
        self.nazwa = self.nazwa.strip()

p = Produkt("  Zeszyt  ", 450)
print(p.nazwa)
try:
    Produkt("Długopis", -1)
except ValueError as blad:
    print(blad)
```

**Wynik:**

```text
Zeszyt
Cena musi być nieujemną liczbą groszy.
```

Kolejność operacji:

1. Konstruktor wpisuje wartości pól do obiektu.
2. Wywoływana jest metoda `__post_init__`.
3. Sprawdzamy reguły i ewentualnie normalizujemy dane.
4. Jeśli metoda zgłosi wyjątek, wywołanie konstruktora nie zwraca poprawnie utworzonego obiektu.

Pamiętaj o granicach: nie jest to automatyczny setter. Jeśli po utworzeniu produktu ustawimy `p.cena_grosze = -5`, metoda się nie wywoła ponownie. W lekcji 13 uczyliśmy się kontrolować zmiany. Czasem wygodniejszym rozwiązaniem jest model, którego pól nie zmieniamy po utworzeniu.

## 10. Obiekty tylko do odczytu — `frozen=True`

Jeśli zapisujemy współrzędne albo kod produktu, często chcemy, aby dana instancja reprezentowała jedną wartość i nie zmieniała jej przypadkiem.

```python-run
from dataclasses import dataclass, FrozenInstanceError, replace

@dataclass(frozen=True)
class Punkt:
    x: int
    y: int

p = Punkt(1, 2)
try:
    p.x = 7
except FrozenInstanceError:
    print("Nie można przypisać do pola.")

q = replace(p, x=7)
print(p)
print(q)
```

**Wynik:**

```text
Nie można przypisać do pola.
Punkt(x=1, y=2)
Punkt(x=7, y=2)
```

`frozen=True` generuje ograniczenia zwykłego przypisywania i usuwania pól. `replace()` tworzy nową instancję, przekazując wartości starych pól oraz wskazane zmiany do konstruktora. Dzięki temu walidacja w `__post_init__` jest wykonywana także dla nowej wersji. Nie jest to zabezpieczenie przed celowym obejściem reguł ani gwarancja głębokiej niezmienności. Jeśli pole zawiera listę, listę wciąż można zmieniać:

```python-run
from dataclasses import dataclass, field

@dataclass(frozen=True)
class Plan:
    zadania: list[str] = field(default_factory=list)

p = Plan()
p.zadania.append("Nauka")
print(p.zadania)
```

Jeśli potrzebujemy niezmiennej kolekcji napisów, lepiej przechować krotkę zamiast listy. Katalog w projekcie będzie przechowywał produkty z polami wyłącznie typu `str` i `int`.

## 11. Od obiektu do słownika, a potem do JSON

Z lekcji 9 znasz format JSON. Moduł `json` nie potrafi domyślnie zapisać każdej dowolnej klasy. Funkcja `asdict()` tworzy słownik z pól instancji dataclass.

```python-run
from dataclasses import dataclass, asdict
import json

@dataclass
class Produkt:
    kod: str
    nazwa: str
    cena_grosze: int

produkt = Produkt("Z1", "Zeszyt", 450)
dane = asdict(produkt)
tekst = json.dumps(dane, ensure_ascii=False)
print(tekst)
odczyt = json.loads(tekst)
odtworzony = Produkt(**odczyt)
print(odtworzony == produkt)
```

**Wynik:**

```text
{"kod": "Z1", "nazwa": "Zeszyt", "cena_grosze": 450}
True
```

Gwiazdki `**` rozpakowują słownik jako argumenty nazwane: `Produkt(kod="Z1", nazwa="Zeszyt", cena_grosze=450)`. Warunkiem jest zgodność kluczy z parametrami konstruktora. Jeśli w pliku brakuje klucza albo występuje nieznany klucz, konstruktor może zgłosić `TypeError`. Nie każdy typ pola jest również zgodny z JSON. Na przykład daty lub zbiory wymagają świadomej konwersji.

`asdict()` przetwarza także zagnieżdżone dataclasses oraz kopiuje ich dane. Nie daje jednak automatycznej funkcji do odtworzenia całej zagnieżdżonej struktury obiektów. Odtworzenie modelu należy do naszego kodu — zobaczymy to w projekcie końcowym poziomu II.

## 12. Projekt główny — katalog szkolnego sklepiku

### Wymagania

Chcemy przechowywać produkty oznaczone unikalnym kodem, wyświetlać ich nazwy i ceny, zmieniać cenę oraz przeszukiwać katalog. Rezygnujemy na razie z menu i zapisu do pliku — chcemy najpierw poprawnie zamodelować dane.

| Plik | Odpowiedzialność |
|---|---|
| `produkt.py` | Poprawny, tylko do odczytu model pojedynczego produktu. |
| `katalog.py` | Zarządzanie kolekcją i unikalnymi kodami. |
| `main.py` | Przykładowe użycie i prezentacja wyniku. |
| `testy.py` | Sprawdzanie reguł. |

Katalog przechowuje słownik, ponieważ znając kod chcemy otrzymać produkt bez ręcznego przeszukiwania całej listy. Model nie musi wiedzieć, czy znajduje się w katalogu. Z katalogu zwracamy krotkę produktów, a produkty są niemodyfikowalne przez zwykłe przypisania.

### 12.1. Model — produkt.py

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Produkt:
    kod: str
    nazwa: str
    cena_grosze: int

    def __post_init__(self):
        if not isinstance(self.kod, str) or not self.kod.strip() or self.kod != self.kod.strip():
            raise ValueError("Podaj niepusty kod bez skrajnych spacji.")
        if not isinstance(self.nazwa, str) or not self.nazwa.strip():
            raise ValueError("Podaj nazwę.")
        if type(self.cena_grosze) is not int or self.cena_grosze < 0:
            raise ValueError("Podaj nieujemną liczbę groszy.")

    def opis(self):
        zlote, grosze = divmod(self.cena_grosze, 100)
        return f"{self.kod}: {self.nazwa} — {zlote},{grosze:02d} zł"
```

Nie modyfikujemy pól modelu po inicjalizacji. Zapis ceny w groszach pozwala uniknąć przybliżeń liczb zmiennoprzecinkowych przy prostych operacjach dodawania. `divmod(450, 100)` zwraca parę `(4, 50)`; część całkowita to złote, reszta to grosze. Zapis `:02d` zapewnia dwie cyfry w części groszowej.

### 12.2. Zarządzanie danymi — katalog.py

```python
from dataclasses import replace
from produkt import Produkt

class Katalog:
    def __init__(self):
        self._produkty = {}

    def dodaj(self, produkt):
        if not isinstance(produkt, Produkt):
            raise TypeError("Oczekiwano produktu.")
        if produkt.kod in self._produkty:
            raise ValueError("Kod już istnieje.")
        self._produkty[produkt.kod] = produkt

    def znajdz(self, kod):
        if kod not in self._produkty:
            raise ValueError("Nie znaleziono produktu.")
        return self._produkty[kod]

    def zmien_cene(self, kod, cena):
        nowy = replace(self.znajdz(kod), cena_grosze=cena)
        self._produkty[kod] = nowy
        return nowy

    def lista(self):
        return tuple(self._produkty.values())

    def szukaj(self, fraza):
        fraza = fraza.casefold()
        return tuple(p for p in self._produkty.values()
                     if fraza in p.nazwa.casefold())
```

Najpierw tworzymy nową wersję produktu, a dopiero później podmieniamy wpis w słowniku. Jeżeli `replace()` wywoła błąd walidacji, stary produkt pozostanie w katalogu. To ten sam niezmiennik, którego uczyliśmy się w lekcji o enkapsulacji.

Wyszukiwanie porównuje tekst bez rozróżniania wielkości liter. `casefold()` jest przydatną metodą przy takim porównaniu. Wyrażenie generujące wewnątrz `tuple(...)` rozłożymy dokładnie na części w następnej lekcji. Na dziś możesz czytać je jako „dla każdego produktu, jeśli nazwa zawiera frazę, dołącz go do wyniku”.

### 12.3. Uruchomienie — main.py

```python
from katalog import Katalog
from produkt import Produkt

def main():
    katalog = Katalog()
    katalog.dodaj(Produkt("Z1", "Zeszyt A5", 450))
    katalog.dodaj(Produkt("D1", "Długopis", 300))
    katalog.zmien_cene("Z1", 500)

    for produkt in katalog.lista():
        print(produkt.opis())

    print("Wyniki wyszukiwania:")
    for produkt in katalog.szukaj("zeszyt"):
        print(produkt.opis())

if __name__ == "__main__":
    main()
```

**Wynik:**

```text
Z1: Zeszyt A5 — 5,00 zł
D1: Długopis — 3,00 zł
Wyniki wyszukiwania:
Z1: Zeszyt A5 — 5,00 zł
```

### 12.4. Testy — testy.py

```python
import unittest
from produkt import Produkt
from katalog import Katalog

class TestKatalog(unittest.TestCase):
    def setUp(self):
        self.katalog = Katalog()
        self.stary = Produkt("Z1", "Zeszyt", 450)
        self.katalog.dodaj(self.stary)

    def test_zmiana_ceny(self):
        nowy = self.katalog.zmien_cene("Z1", 500)
        self.assertEqual(nowy.cena_grosze, 500)
        self.assertEqual(self.stary.cena_grosze, 450)
        self.assertIsNot(nowy, self.stary)

    def test_bledna_cena(self):
        with self.assertRaises(ValueError):
            self.katalog.zmien_cene("Z1", -1)
        self.assertIs(self.katalog.znajdz("Z1"), self.stary)

    def test_duplikat(self):
        with self.assertRaises(ValueError):
            self.katalog.dodaj(Produkt("Z1", "Inny", 10))
        self.assertEqual(len(self.katalog.lista()), 1)

    def test_szukaj(self):
        self.assertEqual(self.katalog.szukaj("ZES"), (self.stary,))
        self.assertEqual(self.katalog.szukaj("brak"), ())

if __name__ == "__main__":
    unittest.main()
```

Uruchom w katalogu projektu `python main.py` oraz `python testy.py` (w niektórych systemach `python3`). `unittest` należy do standardowej biblioteki. Nie musisz jeszcze znać każdego szczegółu: `setUp()` przygotowuje nowy katalog dla każdego testu, `assertEqual()` sprawdza równość, a `assertRaises()` oczekuje wyjątku. Do testów wrócimy dokładniej na poziomie III.

## 13. Typowe błędy początkujących

### Błąd A — dekorator bez importu

```python
@dataclass
class Punkt:
    x: int
```

Brakuje `from dataclasses import dataclass`. Python nie zna nazwy dekoratora. Nie jest to osobne słowo kluczowe języka.

### Błąd B — wymagane pole po domyślnym

```python
@dataclass
class Kontakt:
    email: str = ""
    imie: str
```

Przenieś `imie` przed `email`. Błąd pojawia się już przy definiowaniu klasy, zanim utworzymy obiekt.

### Błąd C — `default_factory=list()`

Przekazuj `list`, nie wynik jej wywołania. Fabryka ma być wywoływalna bez argumentów.

### Błąd D — oczekiwanie automatycznej kontroli typów

`cena: int` nie sprawdza danych z pliku. Zastosuj własną kontrolę w `__post_init__`. Chcąc kontrolować późniejsze zmiany, zastosuj odpowiednio zaprojektowane metody albo niezmienny model.

### Błąd E — duplikat kodu a równość pól

Dwa produkty o takim samym kodzie i różnych nazwach mogą nie być równe według `==`, ale katalog nie powinien akceptować obu. Reguła unikalności należy do katalogu.

### Błąd F — użycie `asdict()` na dowolnej klasie

Funkcja działa na instancjach dataclass. Nie jest uniwersalnym sposobem serializacji wszystkich obiektów. Projektuj jawny format danych, zamiast zakładać, że każdy obiekt da się bezpośrednio zapisać do JSON.

---

## 14. Zadania do samodzielnego wykonania

**Najpierw napisz własny program.** W większości zadań możesz zacząć od samego importu dataclass. Przy zadaniach trudniejszych rozbij wymagania na małe kroki i sprawdzaj jeden warunek naraz.

### Zadanie 1 — książka (łatwe)
Stwórz klasę danych `Ksiazka` z polami tytuł, autor i rok wydania. Utwórz dwa obiekty i wyświetl ich reprezentację oraz sam tytuł pierwszej książki.

### Zadanie 2 — bilet na wydarzenie (łatwe)
Model `Bilet` ma numer i nazwę wydarzenia. Pole `wykorzystany` ma domyślnie wartość `False`. Utwórz dwa bilety, jeden wykorzystany. Sprawdź ich stan.

### Zadanie 3 — punkty na płaszczyźnie (łatwe)
Stwórz trzy punkty z polami x i y. Dwa mają mieć identyczne współrzędne. Porównaj je za pomocą `==` i `is`, a następnie zmień współrzędną drugiego punktu.

### Zadanie 4 — uczeń i oceny (średnie)
Każdy uczeń ma imię i własną pustą listę ocen. Dodaj dwie oceny pierwszemu uczniowi. Udowodnij, że lista drugiego jest nadal pusta.

### Zadanie 5 — prostokąt z walidacją (średnie)
Prostokąt ma dodatnią całkowitą szerokość i wysokość. Użyj `__post_init__` oraz właściwości obliczającej pole. Sprawdź również próbę utworzenia prostokąta z zerową szerokością.

### Zadanie 6 — pozycja magazynu (średnie)
Model ma nazwę, cenę w groszach i liczbę sztuk. Cena i liczba sztuk nie mogą być ujemne. Dodaj metodę zwracającą łączną wartość pozycji w groszach. Przetestuj także wartość `True`, która nie powinna być przyjmowana jako liczba sztuk.

### Zadanie 7 — stałe współrzędne (średnie)
Utwórz niezmienny model `Punkt`. Przesuń punkt o trzy jednostki w prawo za pomocą `replace()`, zachowując starą instancję. Wykaż, że pierwsza instancja się nie zmieniła.

### Zadanie 8 — JSON kontaktu (trudniejsze)
Stwórz kontakt z imieniem, telefonem i opcjonalnym e-mailem. Zmień go na słownik, zapisz do napisu JSON i odtwórz obiekt. Porównaj wynik. Telefon powinien być napisem, by zachować np. początkowe zero.

### Zadanie 9 — lista obecności (trudniejsze)
Model ucznia przechowuje numer i imię. Klasa `ListaObecnosci` przechowuje uczniów po numerze i osobny zbiór numerów obecnych. Nie wolno dodawać duplikatów ani zaznaczyć obecności nieznanego ucznia. Sprawdź te przypadki.

### Zadanie 10 — koszyk (trudniejsze)
Niezmienny model `Pozycja` ma kod, cenę jednostkową w groszach i dodatnią liczbę sztuk. Koszyk przechowuje pozycje, nie dopuszcza powtórzonych kodów i oblicza wartość. Dodaj zmianę ilości przez `replace()`. Niepoprawna liczba sztuk nie może zmienić koszyka.

### Zadanie dodatkowe — plan zajęć
Zbuduj niezmienny model zajęć z nazwą i liczbą minut. Plan gromadzi zajęcia, zwraca ich łączny czas i pozwala wyszukiwać je po fragmencie nazwy. Wyjaśnij, dlaczego sam plan nie musi być dataclass.

---

## 15. Co wyświetli ten program?

### Pytanie 1 — konstruktor
```python
from dataclasses import dataclass

@dataclass
class A:
    x: int
    y: int = 2

print(A(5).y)
```

### Pytanie 2 — adnotacja
```python
from dataclasses import dataclass

@dataclass
class A:
    x: int

print(type(A("7").x).__name__)
```

### Pytanie 3 — porównanie
```python
from dataclasses import dataclass

@dataclass
class A:
    x: int

a = A(3)
b = A(3)
print(a == b, a is b)
```

### Pytanie 4 — osobne kolekcje
```python
from dataclasses import dataclass, field

@dataclass
class A:
    dane: list = field(default_factory=list)

a, b = A(), A()
a.dane.append(9)
print(len(b.dane))
```

### Pytanie 5 — normalizacja
```python
from dataclasses import dataclass

@dataclass
class A:
    x: str

    def __post_init__(self):
        self.x = self.x.strip().upper()

print(A(" abc ").x)
```

### Pytanie 6 — kopia
```python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class A:
    x: int

a = A(4)
b = replace(a, x=6)
print(a.x + b.x)
```

---

## 16. Rozwiązania zadań — zajrzyj dopiero po własnej próbie

### Rozwiązanie 1
```python-run
from dataclasses import dataclass

@dataclass
class Ksiazka:
    tytul: str
    autor: str
    rok: int

a = Ksiazka("Lalka", "Bolesław Prus", 1890)
b = Ksiazka("Quo vadis", "Henryk Sienkiewicz", 1896)
print(a)
print(b)
print(a.tytul)
```
Dekorator wygenerował konstruktor i reprezentację. Pola są dostępne przez kropkę, tak jak w zwykłej klasie.

### Rozwiązanie 2
```python-run
from dataclasses import dataclass

@dataclass
class Bilet:
    numer: int
    wydarzenie: str
    wykorzystany: bool = False

a = Bilet(1, "Konkurs")
b = Bilet(2, "Konkurs", True)
assert not a.wykorzystany
assert b.wykorzystany
print(a.wykorzystany, b.wykorzystany)
```
Wartość domyślną otrzymuje tylko bilet, dla którego nie przekazaliśmy argumentu `wykorzystany`.

### Rozwiązanie 3
```python-run
from dataclasses import dataclass

@dataclass
class Punkt:
    x: int
    y: int

a, b, c = Punkt(2, 3), Punkt(2, 3), Punkt(0, 0)
print(a == b, a is b, a == c)
b.x = 10
print(a == b)
```
Takie same dane nie oznaczają tej samej instancji. Zmiana jednego obiektu wpływa na porównanie pól.

### Rozwiązanie 4
```python-run
from dataclasses import dataclass, field

@dataclass
class Uczen:
    imie: str
    oceny: list[int] = field(default_factory=list)

a, b = Uczen("Ola"), Uczen("Jan")
a.oceny.extend([4, 5])
assert b.oceny == []
print(a.oceny, b.oceny)
```
Fabryka jest wywoływana osobno przy tworzeniu każdej instancji bez podanej listy.

### Rozwiązanie 5
```python-run
from dataclasses import dataclass

@dataclass
class Prostokat:
    szerokosc: int
    wysokosc: int

    def __post_init__(self):
        for bok in (self.szerokosc, self.wysokosc):
            if type(bok) is not int or bok <= 0:
                raise ValueError("Boki mają być dodatnimi liczbami całkowitymi.")

    @property
    def pole(self):
        return self.szerokosc * self.wysokosc

assert Prostokat(3, 4).pole == 12
try:
    Prostokat(0, 4)
except ValueError as blad:
    print(blad)
```
Sprawdzamy oba wymiary, a pole obliczamy na żądanie. Ta klasa kontroluje wartości początkowe, ale nie późniejsze przypisania.

### Rozwiązanie 6
```python-run
from dataclasses import dataclass

@dataclass
class Pozycja:
    nazwa: str
    cena_grosze: int
    sztuki: int

    def __post_init__(self):
        if not isinstance(self.nazwa, str) or not self.nazwa.strip():
            raise ValueError("Brak nazwy.")
        for liczba in (self.cena_grosze, self.sztuki):
            if type(liczba) is not int or liczba < 0:
                raise ValueError("Wymagana nieujemna liczba całkowita.")

    def wartosc(self):
        return self.cena_grosze * self.sztuki

print(Pozycja("Długopis", 300, 4).wartosc())
try:
    Pozycja("Długopis", 300, True)
except ValueError as blad:
    print(blad)
```
`type(... ) is int` odrzuca wartości logiczne. Wartość pozycji to 1200 groszy.

### Rozwiązanie 7
```python-run
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Punkt:
    x: int
    y: int

p = Punkt(2, 7)
q = replace(p, x=p.x + 3)
assert p.x == 2 and q.x == 5
print(p, q)
```
`replace()` tworzy nowy obiekt i nie zmienia starego.

### Rozwiązanie 8
```python-run
from dataclasses import dataclass, asdict
import json

@dataclass
class Kontakt:
    imie: str
    telefon: str
    email: str = ""

a = Kontakt("Ola", "012345678")
tekst = json.dumps(asdict(a), ensure_ascii=False)
b = Kontakt(**json.loads(tekst))
assert a == b
print(tekst)
```
Numer telefonu pozostaje napisem. Zamiana na liczbę usunęłaby początkowe zero.

### Rozwiązanie 9
```python-run
from dataclasses import dataclass

@dataclass(frozen=True)
class Uczen:
    numer: int
    imie: str

class ListaObecnosci:
    def __init__(self):
        self._uczniowie = {}
        self._obecni = set()

    def dodaj(self, uczen):
        if uczen.numer in self._uczniowie:
            raise ValueError("Numer zajęty.")
        self._uczniowie[uczen.numer] = uczen

    def zaznacz(self, numer):
        if numer not in self._uczniowie:
            raise ValueError("Nieznany uczeń.")
        self._obecni.add(numer)

    def obecni(self):
        return tuple(self._uczniowie[n] for n in sorted(self._obecni))

lista = ListaObecnosci()
lista.dodaj(Uczen(1, "Ola"))
lista.zaznacz(1)
for dzialanie in (lambda: lista.dodaj(Uczen(1, "Jan")),
                  lambda: lista.zaznacz(99)):
    try:
        dzialanie()
    except ValueError as blad:
        print(blad)
assert lista.obecni() == (Uczen(1, "Ola"),)
print(lista.obecni())
```
Słownik pilnuje unikalnych numerów, a zbiór nie przechowuje powtórzeń. Dwie krótkie funkcje `lambda` pozwalają tu sprawdzić dwa błędne wywołania bez wykonywania ich wcześniej; można zamiast nich napisać dwa osobne bloki try/except.

### Rozwiązanie 10
```python-run
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Pozycja:
    kod: str
    cena: int
    ilosc: int

    def __post_init__(self):
        if not self.kod:
            raise ValueError("Brak kodu.")
        if type(self.cena) is not int or self.cena < 0:
            raise ValueError("Błędna cena.")
        if type(self.ilosc) is not int or self.ilosc <= 0:
            raise ValueError("Błędna ilość.")

class Koszyk:
    def __init__(self):
        self._pozycje = {}

    def dodaj(self, pozycja):
        if pozycja.kod in self._pozycje:
            raise ValueError("Kod już istnieje.")
        self._pozycje[pozycja.kod] = pozycja

    def zmien_ilosc(self, kod, ilosc):
        if kod not in self._pozycje:
            raise ValueError("Nieznany kod.")
        nowa = replace(self._pozycje[kod], ilosc=ilosc)
        self._pozycje[kod] = nowa

    def wartosc(self):
        return sum(p.cena * p.ilosc for p in self._pozycje.values())

koszyk = Koszyk()
koszyk.dodaj(Pozycja("A", 500, 2))
koszyk.zmien_ilosc("A", 3)
try:
    koszyk.zmien_ilosc("A", 0)
except ValueError:
    print("Odrzucono zmianę.")
assert koszyk.wartosc() == 1500
print(koszyk.wartosc())
```
Nowa pozycja jest tworzona przed zastąpieniem starej. Jeśli walidacja odrzuci ilość, przypisanie do słownika nie nastąpi.

### Rozwiązanie dodatkowe
```python-run
from dataclasses import dataclass

@dataclass(frozen=True)
class Zajecia:
    nazwa: str
    minuty: int

    def __post_init__(self):
        if not self.nazwa.strip() or type(self.minuty) is not int or self.minuty <= 0:
            raise ValueError("Niepoprawne zajęcia.")

class Plan:
    def __init__(self):
        self._zajecia = []

    def dodaj(self, zajecia):
        self._zajecia.append(zajecia)

    def czas(self):
        return sum(z.minuty for z in self._zajecia)

    def szukaj(self, fraza):
        return [z for z in self._zajecia if fraza.casefold() in z.nazwa.casefold()]

plan = Plan()
plan.dodaj(Zajecia("Matematyka", 45))
plan.dodaj(Zajecia("Informatyka", 90))
assert plan.czas() == 135
print(plan.szukaj("mat"))
```
Plan jest klasą zarządzającą listą. Może być dataclass, ale nie uzyskujemy tu znaczącej korzyści — potrzebujemy głównie bezpiecznych operacji na kolekcji.

## 17. Odpowiedzi do pytań „Co wyświetli program?”

| Pytanie | Wynik | Dlaczego? |
|---|---|---|
| 1 | `2` | Konstruktor używa wartości domyślnej. |
| 2 | `str` | Adnotacja nie wymusza typu. |
| 3 | `True False` | Równe pola, inne instancje. |
| 4 | `0` | Fabryka utworzyła dwie niezależne listy. |
| 5 | `ABC` | Metoda `__post_init__` usuwa spacje i zamienia litery. |
| 6 | `10` | Stara wartość to 4, nowa to 6. |

## 18. Słowniczek

| Pojęcie | Znaczenie |
|---|---|
| Model danych | Klasa reprezentująca dane i ich reguły. |
| `@dataclass` | Dekorator generujący typowe metody na podstawie pól. |
| Adnotacja typu | Opis oczekiwanego typu, a nie automatyczna kontrola wartości. |
| `__repr__` | Tekstowa reprezentacja przydatna programiście. |
| `default_factory` | Funkcja tworząca nową wartość domyślną. |
| `__post_init__` | Metoda wywoływana przez wygenerowany konstruktor po inicjalizacji pól. |
| `frozen=True` | Ograniczenie zwykłych zmian pól po utworzeniu obiektu. |
| `replace()` | Tworzenie nowej instancji na podstawie starej. |
| `asdict()` | Konwersja pól instancji dataclass na słownik. |

## 19. Podsumowanie i sprawdzenie wiedzy

Dataclass nie jest lepsza od każdej zwykłej klasy. Jest wygodna tam, gdzie chcemy jasno opisać pola obiektu i nie pisać ponownie powtarzalnych metod. Reguły, walidacja i odpowiedzialność klasy pozostają decyzją programisty.

Bez notatek spróbuj napisać klasę danych `Film`, zawierającą tytuł, długość w minutach i ocenę. Sprawdź, czy umiesz odrzucić tytuł pusty oraz niedodatni czas, porównać dwa filmy i utworzyć nową wersję oceny nie zmieniając starej. Wyjaśnij, dlaczego sama adnotacja `int` nie wystarcza do ochrony czasu.

W kolejnej lekcji będziemy pracować z wieloma obiektami jednocześnie: wybierać dane, przekształcać je, sortować i obliczać podsumowania. To przygotuje nas do samodzielnego projektu kończącego poziom II.
