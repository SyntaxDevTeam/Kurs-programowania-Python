# Python od zera — zbiór zadań tekstowych do lekcji 1–3

**30 zadań do samodzielnego rozwiązania · poziom początkujący · wydanie 1.0**

Ten zeszyt ćwiczeń jest uzupełnieniem trzech pierwszych lekcji kursu:

- **Lekcja 1:** `print()`, zmienne, `input()`, `int()`, podstawowe działania, f-stringi, `if` i `else`.
- **Lekcja 2:** działania matematyczne, `%`, `//`, porównania, `if` / `elif` / `else`, `and`, `or`, `not`.
- **Lekcja 3:** pętle `for`, `while`, `range()`, zmienne sumujące, `break` i `continue`.

## Jak korzystać z tego zbioru

1. Rozwiązuj zadania po kolei. Zadania późniejsze mogą wykorzystywać wiadomości z poprzednich lekcji.
2. W każdym zadaniu utwórz **osobny plik `.py`**, np. `zadanie_01.py`.
3. Czytaj **treść i wymagania**, a potem spróbuj napisać własny program.
4. Uruchom program z podanymi danymi przykładowymi; sprawdź też inne liczby i odpowiedzi.
5. Dopiero po samodzielnej próbie otwórz osobny plik `Python_Lekcje_1-3_Odpowiedzi.md`.

**Uwaga:** Przykłady przedstawiają przede wszystkim oczekiwane wyniki, bez tekstu pytań wpisywanych przez `input()`. Twoje komunikaty zachęcające do wpisania danych mogą brzmieć inaczej. Zakładamy poprawne dane liczbowe (zgodnie z opisem danego zadania); obsługę błędów wprowadzania poznasz na dalszych lekcjach.

**Zasada:** nie używaj jeszcze list, funkcji tworzonych przez `def`, bibliotek (`math`, `random`) ani instrukcji `try/except`. Wszystkie zadania można rozwiązać wyłącznie materiałem z lekcji 1–3.

---

# Lekcja 1 — Pierwsze programy i zmienne

## Zadanie 01. Tablica ogłoszeń

**Poziom:** łatwe

**Sytuacja:** W szkolnym korytarzu ma pojawić się elektroniczna tablica informacyjna. Napisz program, który bez pytania użytkownika wyświetli trzy oddzielne wiersze: nazwę szkoły, numer sali oraz godzinę rozpoczęcia spotkania.

**Polecenie:** Wyświetl dokładnie: `Liceum Kopernika`, `Sala: 12`, `Spotkanie: 15:30`. Każdy komunikat ma znaleźć się w osobnej linii.

**Przykładowy wynik / zachowanie programu:**

```text
Liceum Kopernika
Sala: 12
Spotkanie: 15:30
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Wystarczą trzy wywołania `print()`.

</details>

---

## Zadanie 02. Wizytówka ucznia

**Poziom:** łatwe

**Sytuacja:** Na zajęciach przygotowujesz cyfrową wizytówkę. Program przechowuje imię, wiek i nazwę ulubionego przedmiotu w osobnych zmiennych, a potem buduje z nich jedno zdanie.

**Polecenie:** Ustaw przykładowo `imie = "Ola"`, `wiek = 16`, `przedmiot = "biologia"`. Wyświetl: `Mam na imię Ola, mam 16 lat, a mój ulubiony przedmiot to biologia.` Nie pobieraj danych z klawiatury.

**Przykładowy wynik / zachowanie programu:**

```text
Mam na imię Ola, mam 16 lat, a mój ulubiony przedmiot to biologia.
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Połącz zmienne z tekstem za pomocą f-stringa, czyli napisu zaczynającego się od `f`.

</details>

---

## Zadanie 03. Powitanie w szkolnym klubie

**Poziom:** łatwe

**Sytuacja:** Nowa osoba zapisuje się do szkolnego klubu. Komputer ma zapytać o jej imię oraz nazwę klubu, a następnie wyświetlić powitanie wykorzystujące obie odpowiedzi.

**Polecenie:** Pobierz dwa napisy za pomocą `input()`. Dla odpowiedzi `Maja` i `robotyka` wyświetl `Cześć, Maja! Witamy w klubie robotyka.`

**Przykładowy wynik / zachowanie programu:**

```text
Cześć, Maja! Witamy w klubie robotyka.
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

`input()` zwraca tekst; tutaj nie stosuj `int()`.

</details>

---

## Zadanie 04. Punkty za aktywność

**Poziom:** łatwe

**Sytuacja:** Uczeń dostał na początku tygodnia 8 punktów za aktywność, a potem nauczyciel przyznał mu jeszcze 5 punktów. Napisz program, który zmienia zapamiętaną liczbę punktów i pokazuje nowy wynik.

**Polecenie:** Zapisz `punkty = 8`, następnie zwiększ tę samą zmienną o `5`. Wyświetl `Po nagrodzie masz 13 punktów.`

**Przykładowy wynik / zachowanie programu:**

```text
Po nagrodzie masz 13 punktów.
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Przypisz do `punkty` wynik dodania jej dotychczasowej wartości i `5`.

</details>

---

## Zadanie 05. Kiermasz ciastek

**Poziom:** średnie

**Sytuacja:** Dwie klasy przyniosły ciastka na szkolny kiermasz. Organizator chce poznać ich łączną liczbę.

**Polecenie:** Zapytaj o liczbę ciastek klasy A i klasy B (liczby całkowite). Oblicz sumę. Dla `17` oraz `23` wyświetl `Razem przygotowano 40 ciastek.`

**Przykładowy wynik / zachowanie programu:**

```text
Razem przygotowano 40 ciastek.
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Pamiętaj o `int(input(...))`, ponieważ sam `input()` daje tekst.

</details>

---

## Zadanie 06. Kapsuła czasu

**Poziom:** średnie

**Sytuacja:** Szkoła przygotowuje kapsułę czasu, którą otworzy za 7 lat. Program powinien obliczyć, ile lat będzie wtedy miała wskazana osoba.

**Polecenie:** Zapytaj o imię i obecny wiek (liczba całkowita). Dla `Bartek` i `15` wyświetl `Bartek, twój wiek za 7 lat: 22.` Zakładamy poprawnie wpisany nieujemny wiek.

**Przykładowy wynik / zachowanie programu:**

```text
Bartek, twój wiek za 7 lat: 22.
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Dodaj `7` do zmiennej `wiek` i użyj f-stringa.

</details>

---

## Zadanie 07. Plakat na ścianę

**Poziom:** średnie

**Sytuacja:** Klasa chce przygotować plakat o prostokątnym kształcie. Nauczyciel musi znać jego pole powierzchni.

**Polecenie:** Zapytaj o szerokość i wysokość w centymetrach (dodatnie liczby całkowite). Oblicz pole jako szerokość razy wysokość. Dla `30` i `20` wypisz `Pole plakatu: 600 cm2.`

**Przykładowy wynik / zachowanie programu:**

```text
Pole plakatu: 600 cm2.
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Do mnożenia w Pythonie służy `*`.

</details>

---

## Zadanie 08. Bilety na szkolne kino

**Poziom:** średnie

**Sytuacja:** W szkolnym kinie jeden bilet kosztuje 12 zł. Grupa uczniów chce sprawdzić, ile zapłaci za wszystkie bilety.

**Polecenie:** W programie ustaw `cena = 12`, zapytaj o liczbę biletów (liczba całkowita, nieujemna), oblicz koszt. Dla `4` wyświetl `Koszt 4 biletów: 48 zł.`

**Przykładowy wynik / zachowanie programu:**

```text
Koszt 4 biletów: 48 zł.
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Cena pojedynczego biletu pomnożona przez liczbę biletów daje koszt całkowity.

</details>

---

## Zadanie 09. Domowy budżet na wycieczkę

**Poziom:** trudniejsze

**Sytuacja:** Uczennica uzbierała pieniądze na wycieczkę. Chce policzyć, ile jej zostanie po zakupie biletu kolejowego i posiłku.

**Polecenie:** Zapytaj o kwotę oszczędności, cenę biletu i cenę posiłku (całkowite liczby złotych). Oblicz pozostałą kwotę. Dla `100`, `38`, `24` wyświetl `Pozostało: 38 zł.` Załóż, że oszczędności wystarczają na zakupy.

**Przykładowy wynik / zachowanie programu:**

```text
Pozostało: 38 zł.
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Od początkowej kwoty odejmij dwie ceny.

</details>

---

## Zadanie 10. Wstęp na wydarzenie dla pełnoletnich

**Poziom:** trudniejsze

**Sytuacja:** Organizator wydarzenia może wpuścić wyłącznie osoby mające co najmniej 18 lat. Program pomaga sprawdzić warunek wieku.

**Polecenie:** Pobierz wiek jako liczbę całkowitą. Jeśli wiek jest co najmniej 18, wyświetl `Możesz wejść.` W przeciwnym razie `Wstęp od 18 lat.` Sprawdź działanie dla 17 i 18 lat.

**Przykładowy wynik / zachowanie programu:**

```text
Dla 17: Wstęp od 18 lat.
Dla 18: Możesz wejść.
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Wystarczy `if`, `else` oraz porównanie `>=`.

</details>

---


# Lekcja 2 — Operatory, porównania i warunki

## Zadanie 11. Temperatura za oknem

**Poziom:** łatwe

**Sytuacja:** Szkolny termometr przesyła temperaturę w pełnych stopniach Celsjusza. Program ma opisać, czy jest mróz, zero stopni czy temperatura dodatnia.

**Polecenie:** Zapytaj o temperaturę jako liczbę całkowitą. Dla wartości mniejszej od zera wyświetl `Mróz.`, dla zera `Zero stopni.`, a dla dodatniej `Powyżej zera.`

**Przykładowy wynik / zachowanie programu:**

```text
Dla -5: Mróz.
Dla 0: Zero stopni.
Dla 3: Powyżej zera.
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Użyj `if`, `elif`, `else`.

</details>

---

## Zadanie 12. Pakowanie kredek

**Poziom:** łatwe

**Sytuacja:** Kredki pakowane są w pudełka po 6 sztuk. Pracownik chce wiedzieć, ile pełnych pudełek przygotuje i ile kredek zostanie bez pudełka.

**Polecenie:** Pobierz liczbę kredek (nieujemna liczba całkowita). Wyświetl liczbę pełnych pudełek i resztę. Dla `20` powinno wyjść `Pudełka: 3` oraz `Pozostałe kredki: 2`.

**Przykładowy wynik / zachowanie programu:**

```text
Pudełka: 3
Pozostałe kredki: 2
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Dzielenie całkowite to `//`, a reszta z dzielenia to `%`.

</details>

---

## Zadanie 13. Minuty zamienione na godziny

**Poziom:** średnie

**Sytuacja:** Film edukacyjny trwa określoną liczbę minut. Chcesz wyświetlić jego długość w godzinach i pozostałych minutach.

**Polecenie:** Pobierz nieujemną całkowitą liczbę minut. Dla `135` wyświetl `2 godz. 15 min.`. Nie używaj bibliotek ani liczb zmiennoprzecinkowych.

**Przykładowy wynik / zachowanie programu:**

```text
2 godz. 15 min.
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Podziel minuty przez 60, osobno oblicz resztę z dzielenia przez 60.

</details>

---

## Zadanie 14. Ocena ze sprawdzianu

**Poziom:** średnie

**Sytuacja:** Sprawdzian można napisać na maksymalnie 100 punktów. Nauczyciel chce otrzymać kategorię wyniku.

**Polecenie:** Pobierz liczbę punktów. Najpierw odrzuć wyniki spoza zakresu 0–100 komunikatem `Nieprawidłowy wynik.`. Następnie przyznaj: poniżej 50 `Do poprawy.`, od 50 do 74 `Dostatecznie.`, od 75 do 89 `Dobrze.`, od 90 do 100 `Bardzo dobrze.`

**Przykładowy wynik / zachowanie programu:**

```text
Dla 72: Dostatecznie.
Dla 101: Nieprawidłowy wynik.
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Najpierw sprawdź zakres przez `or`; później użyj kolejnych `elif` od najniższego progu.

</details>

---

## Zadanie 15. Wejście na basen

**Poziom:** średnie

**Sytuacja:** Na basen można wejść samodzielnie od 14. roku życia. Młodsza osoba może wejść wyłącznie z opiekunem.

**Polecenie:** Zapytaj o wiek (liczba całkowita) i obecność opiekuna (`1` = tak, `0` = nie). Jeśli wiek jest co najmniej 14 **lub** obecny jest opiekun, wyświetl `Wejście dozwolone.` W przeciwnym razie `Wymagany opiekun.`. Zakładamy wiek nieujemny i odpowiedź 0 albo 1.

**Przykładowy wynik / zachowanie programu:**

```text
Dla wieku 12 i opiekuna 1: Wejście dozwolone.
Dla wieku 12 i opiekuna 0: Wymagany opiekun.
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Połącz warunki operatorem `or`; równość sprawdzamy `==`.

</details>

---

## Zadanie 16. Bilet autobusowy ze zniżką

**Poziom:** średnie

**Sytuacja:** Zwykły bilet kosztuje 10 zł. Uczniowie mają 50% zniżki. Program oblicza cenę na podstawie odpowiedzi użytkownika.

**Polecenie:** Zapytaj, czy osoba jest uczniem (`1` = tak, `0` = nie). Jeśli tak, wyświetl `Cena biletu: 5 zł.`, jeśli nie `Cena biletu: 10 zł.` Nie stosuj pętli.

**Przykładowy wynik / zachowanie programu:**

```text
Dla 1: Cena biletu: 5 zł.
Dla 0: Cena biletu: 10 zł.
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Ustaw bazową cenę 10 i zmień ją tylko przy spełnieniu warunku.

</details>

---

## Zadanie 17. Najwyższy wynik

**Poziom:** trudniejsze

**Sytuacja:** Trzech uczniów zdobyło różne lub takie same wyniki punktowe. Program powinien znaleźć największą liczbę bez używania pętli.

**Polecenie:** Zapytaj o trzy liczby całkowite i wyświetl największą z nich. Dla `15`, `28`, `28` wynik ma brzmieć `Najwyższy wynik: 28`. Nie używaj `max()`.

**Przykładowy wynik / zachowanie programu:**

```text
Najwyższy wynik: 28
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Porównaj pierwszą liczbę z pozostałymi, później drugą. Zwróć uwagę na możliwe remisy.

</details>

---

## Zadanie 18. Kalkulator z wyborem działania

**Poziom:** trudniejsze

**Sytuacja:** Szkolny kalkulator przyjmuje dwie liczby całkowite oraz znak działania: `+`, `-`, `*` albo `/`. Uczeń chce zobaczyć wynik w konsoli.

**Polecenie:** Dla `+`, `-` i `*` wyświetl `Wynik: ...`. Dla `/` najpierw sprawdź, czy druga liczba jest zerem: jeżeli tak, wypisz `Nie można dzielić przez zero.`. Przy znaku innym niż cztery wymienione wypisz `Nieznane działanie.`. Wynik dzielenia może być ułamkiem.

**Przykładowy wynik / zachowanie programu:**

```text
Dla 8, 0 i /: Nie można dzielić przez zero.
Dla 8, 2 i /: Wynik: 4.0
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Zastosuj `if`, kilka `elif`, `else`, a przy dzieleniu dodatkowy warunek `if`.

</details>

---

## Zadanie 19. Czy zmieścisz się w budżecie?

**Poziom:** trudniejsze

**Sytuacja:** W księgarni kupujesz dwa rodzaje produktów. Każdy zeszyt kosztuje 7 zł, a każda książka 25 zł. Dysponujesz określonym budżetem.

**Polecenie:** Pobierz liczbę zeszytów, liczbę książek i budżet (nieujemne liczby całkowite). Wylicz koszt zakupów. Jeśli budżet wystarcza, wypisz `Zakup możliwy. Zostanie: X zł.`, w przeciwnym razie `Brakuje: X zł.`. Dla 3 zeszytów, 2 książek i 80 zł ma zostać 9 zł.

**Przykładowy wynik / zachowanie programu:**

```text
Zakup możliwy. Zostanie: 9 zł.
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Najpierw policz koszt. Następnie porównaj `budzet >= koszt` i w obu wariantach oblicz właściwą różnicę.

</details>

---

## Zadanie 20. Numer do szkolnego konkursu

**Poziom:** trudniejsze

**Sytuacja:** Do konkursu można zgłosić numer uczestnika od 10 do 99. Dodatkowy warunek: numer musi być parzysty.

**Polecenie:** Pobierz liczbę całkowitą. Jeśli mieści się w przedziale 10–99 **i** jest parzysta, wypisz `Numer zaakceptowany.` W innym wypadku `Numer odrzucony.`. Sprawdź liczby 10, 11, 100.

**Przykładowy wynik / zachowanie programu:**

```text
Dla 10: Numer zaakceptowany.
Dla 11: Numer odrzucony.
Dla 100: Numer odrzucony.
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Trzy warunki połącz przez `and`: dolna granica, górna granica i reszta z dzielenia przez dwa.

</details>

---


# Lekcja 3 — Pętle `for` i `while`

## Zadanie 21. Numerowanie ławek

**Poziom:** łatwe

**Sytuacja:** W sali ustawiono 12 ławek. Nauczyciel potrzebuje programu, który wyświetli numery od 1 do 12, każdy w osobnej linii.

**Polecenie:** Użyj pętli `for` i `range()`. Program nie może wypisywać 12 osobnych instrukcji `print()`.

**Przykładowy wynik / zachowanie programu:**

```text
1
2
3
...
12
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

W `range()` górna granica nie jest uwzględniana.

</details>

---

## Zadanie 22. Tabliczka mnożenia na życzenie

**Poziom:** łatwe

**Sytuacja:** Uczeń chce poćwiczyć tabliczkę mnożenia dowolnej liczby przez liczby od 1 do 10.

**Polecenie:** Zapytaj o jedną liczbę całkowitą. W pętli `for` wyświetl 10 działań w postaci `7 * 1 = 7` ... `7 * 10 = 70`, gdy użytkownik wpisze `7`.

**Przykładowy wynik / zachowanie programu:**

```text
7 * 1 = 7
7 * 2 = 14
...
7 * 10 = 70
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Liczba użytkownika nie zmienia się; w pętli zmienia się mnożnik.

</details>

---

## Zadanie 23. Suma numerów startowych

**Poziom:** średnie

**Sytuacja:** W zawodach przyznano numery od 1 do N. Organizator chce znać sumę wszystkich tych numerów.

**Polecenie:** Zapytaj o dodatnią liczbę całkowitą `N`. Zastosuj pętlę `for` i zmienną sumującą. Dla `N = 5` wynik to `Suma: 15`. Nie korzystaj z `sum()`.

**Przykładowy wynik / zachowanie programu:**

```text
Suma: 15
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Przed pętlą ustaw `suma = 0`, a w pętli dodawaj kolejne numery.

</details>

---

## Zadanie 24. Plan treningu co 10 minut

**Poziom:** średnie

**Sytuacja:** Trener chce wypisać kolejne momenty kontroli postępu treningu: 10, 20, 30, ..., 90 minut.

**Polecenie:** Wykorzystaj `range()` z trzema argumentami, a na ekranie wyświetl wiersze `10 min`, `20 min` aż do `90 min`. Nie pobieraj danych od użytkownika.

**Przykładowy wynik / zachowanie programu:**

```text
10 min
20 min
...
90 min
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Trzeci argument w `range(start, koniec, krok)` określa, co ile zwiększać liczbę.

</details>

---

## Zadanie 25. Suma parzystych numerów

**Poziom:** średnie

**Sytuacja:** W magazynie oznaczono paczki kolejnymi numerami. Potrzebna jest suma numerów tych paczek, które mają numer parzysty.

**Polecenie:** Zapytaj o dodatnie `N` i dodaj wszystkie liczby parzyste od 1 do N włącznie. Dla `N = 8` wyświetl `Suma parzystych: 20`. Użyj `for`, `if` i `%`.

**Przykładowy wynik / zachowanie programu:**

```text
Suma parzystych: 20
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Sprawdź dla każdej liczby, czy reszta z dzielenia przez 2 wynosi 0.

</details>

---

## Zadanie 26. Hasło do szkolnej pracowni

**Poziom:** średnie

**Sytuacja:** Drzwi do pracowni otwiera hasło `python3`. Użytkownik może próbować tyle razy, ile potrzebuje, dopóki nie poda prawidłowego hasła.

**Polecenie:** Pobierz hasło w pętli `while`. Każda zła odpowiedź ma skutkować komunikatem `Błędne hasło.`. Po wpisaniu `python3` wypisz `Dostęp przyznany.` i zakończ program. Nie używaj żadnych bibliotek.

**Przykładowy wynik / zachowanie programu:**

```text
Próba: abc → Błędne hasło.
Próba: python3 → Dostęp przyznany.
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Możesz wykorzystać `while True` oraz `break` po poprawnym haśle.

</details>

---

## Zadanie 27. Skarbonka na rower

**Poziom:** trudniejsze

**Sytuacja:** Uczeń odkłada kolejne kwoty na rower. Chce wiedzieć, kiedy suma wpłat osiągnie ustalony cel.

**Polecenie:** Zapytaj o dodatni cel w złotych. Następnie w pętli `while` pytaj o kolejne wpłaty (dodatnie liczby całkowite). Po każdej wpłacie wyświetl `Zebrano: X zł.`. Gdy zebrana suma osiągnie lub przekroczy cel, wyświetl `Cel osiągnięty!` i zakończ. Dla celu 50 i wpłat 20, 15, 20 zebrana suma wynosi 55.

**Przykładowy wynik / zachowanie programu:**

```text
Zebrano: 20 zł.
Zebrano: 35 zł.
Zebrano: 55 zł.
Cel osiągnięty!
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Na początku ustaw `zebrano = 0` i powtarzaj pętlę, dopóki `zebrano < cel`.

</details>

---

## Zadanie 28. Zgadnij liczbę w pięciu próbach

**Poziom:** trudniejsze

**Sytuacja:** Komputer „ukrywa” liczbę 13. Gracz ma najwyżej pięć prób na jej odgadnięcie i otrzymuje podpowiedzi.

**Polecenie:** Ustaw `sekret = 13`. W pętli zapytaj o liczbę całkowitą maksymalnie pięć razy. Po za małej odpowiedzi wypisz `Za mało.`, po za dużej `Za dużo.`. Po trafieniu wypisz `Zgadłeś!` i przerwij pętlę. Jeśli po pięciu próbach nie zgadnięto, wyświetl `Koniec prób. Szukana liczba to 13.`. Każda wpisana liczba liczy się jako próba.

**Przykładowy wynik / zachowanie programu:**

```text
Dla prób 10, 15, 13: Za mało. / Za dużo. / Zgadłeś!
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Licz próby zmienną `proba`. Możesz zastosować `while proba < 5` i po wyjściu sprawdzić, czy ostatnia odpowiedź była poprawna.

</details>

---

## Zadanie 29. Numery zawodników z pominięciem rezerwowych

**Poziom:** trudniejsze

**Sytuacja:** W zawodach zgłoszono zawodników z numerami od 1 do 15. Każdy numer podzielny przez 4 należy do zawodnika rezerwowego i nie powinien znaleźć się na liście startowej.

**Polecenie:** Użyj `for`, `range()`, `%` i `continue`. Wyświetl każdy numer od 1 do 15 oprócz 4, 8 i 12. Każdy numer wypisz w osobnym wierszu.

**Przykładowy wynik / zachowanie programu:**

```text
1
2
3
5
...
15
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Gdy numer jest podzielny przez 4, wykonaj `continue` zamiast `print()`.

</details>

---

## Zadanie 30. Kasa szkolnego muzeum

**Poziom:** trudniejsze

**Sytuacja:** W szkolnym muzeum sprzedawane są dwa rodzaje biletów: normalny za 12 zł i ulgowy za 7 zł. Kasjer chce przyjmować kolejne wybory, aż zakończy sprzedaż.

**Polecenie:** Wyświetl menu: `1 - normalny (12 zł)`, `2 - ulgowy (7 zł)`, `0 - koniec`. Pytaj o wybór w pętli. Dla 1 lub 2 zwiększ sumę i liczbę sprzedanych biletów. Dla 0 zakończ. Dla innych liczb pokaż `Nieznana opcja.` i nie doliczaj biletu. Na końcu wyświetl `Bilety: X` oraz `Utarg: Y zł`. Dla wejść 1, 2, 2, 0 wynik to 3 bilety i 26 zł.

**Przykładowy wynik / zachowanie programu:**

```text
Bilety: 3
Utarg: 26 zł
```

<details>
<summary>Podpowiedź (otwórz dopiero w razie potrzeby)</summary>

Przed pętlą ustaw liczniki na zero. Użyj `while True`, rozgałęzienia `if/elif/else` i `break` dla zera.

</details>

---

## Jak ocenić własne postępy?

Po każdym zadaniu zaznacz sobie wynik: **Z** (zrobione samodzielnie), **P** (zrobione z podpowiedzią), **R** (zrobione po przejrzeniu rozwiązania). Wróć kolejnego dnia do zadań oznaczonych P lub R.

Najważniejsza jest umiejętność samodzielnego wytłumaczenia każdej linijki swojego programu. Jeśli umiesz zmienić dane lub reguły i program nadal działa poprawnie, to bardzo dobry znak.
