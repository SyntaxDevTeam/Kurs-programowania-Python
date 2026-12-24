# Python od zera — odpowiedzi do zadań z lekcji 1–3

**Osobny zeszyt rozwiązań · 30 kompletnych programów z wyjaśnieniami**

> **Najpierw rozwiąż zadanie samodzielnie.** Tu znajdują się przykładowe rozwiązania, nie jedyne poprawne rozwiązania. Kod możesz wkleić do pliku `zadanie_XX.py` i uruchomić Pythonem.

Rozwiązania korzystają tylko z materiału przerobionego w lekcjach 1–3. Nie używają list, `def`, modułów ani obsługi wyjątków. Przyjmują poprawne dane wejściowe zgodne z poleceniami.

W przykładach z `input()` program dodatkowo wyświetla pytania, których nie powtarzamy w podanych wynikach testowych.

---

# Lekcja 1 — Pierwsze programy i zmienne

## Rozwiązanie 01. Tablica ogłoszeń

```python
print("Liceum Kopernika")
print("Sala: 12")
print("Spotkanie: 15:30")
```

**Dlaczego to działa?** Każde `print()` tworzy osobny wiersz. Nie potrzeba jeszcze zmiennych ani danych wejściowych.

**Sprawdź:**

```text
Liceum Kopernika
Sala: 12
Spotkanie: 15:30
```

---

## Rozwiązanie 02. Wizytówka ucznia

```python
imie = "Ola"
wiek = 16
przedmiot = "biologia"

print(f"Mam na imię {imie}, mam {wiek} lat, a mój ulubiony przedmiot to {przedmiot}.")
```

**Dlaczego to działa?** Zmienna przechowuje wartość, a zapis `{imie}` wewnątrz f-stringa wstawia ją do tekstu.

**Sprawdź:**

```text
Mam na imię Ola, mam 16 lat, a mój ulubiony przedmiot to biologia.
```

---

## Rozwiązanie 03. Powitanie w szkolnym klubie

```python
imie = input("Jak masz na imię? ")
klub = input("Jaki klub wybierasz? ")

print(f"Cześć, {imie}! Witamy w klubie {klub}.")
```

**Dlaczego to działa?** Każde `input()` zapisuje osobną odpowiedź. Do zbudowania powitania wystarcza jeden f-string.

**Sprawdź:**

```text
Cześć, Maja! Witamy w klubie robotyka.
```

---

## Rozwiązanie 04. Punkty za aktywność

```python
punkty = 8
punkty = punkty + 5
print(f"Po nagrodzie masz {punkty} punktów.")
```

**Dlaczego to działa?** Wyrażenie po prawej stronie `=` jest obliczane jako pierwsze. Dopiero później nowa wartość trafia do zmiennej.

**Sprawdź:**

```text
Po nagrodzie masz 13 punktów.
```

---

## Rozwiązanie 05. Kiermasz ciastek

```python
klasa_a = int(input("Ile ciastek ma klasa A? "))
klasa_b = int(input("Ile ciastek ma klasa B? "))

razem = klasa_a + klasa_b
print(f"Razem przygotowano {razem} ciastek.")
```

**Dlaczego to działa?** `int()` zmienia wpisany tekst na liczbę, dzięki czemu `+` wykonuje dodawanie zamiast łączenia napisów.

**Sprawdź:**

```text
Razem przygotowano 40 ciastek.
```

---

## Rozwiązanie 06. Kapsuła czasu

```python
imie = input("Podaj imię: ")
wiek = int(input("Podaj obecny wiek: "))

przyszly_wiek = wiek + 7
print(f"{imie}, twój wiek za 7 lat: {przyszly_wiek}.")
```

**Dlaczego to działa?** Wiek jest liczbą całkowitą, więc możemy dodać do niego 7. Neutralny komunikat „Twój wiek za 7 lat” nie wymaga wybierania form „rok”, „lata” i „lat”.

**Sprawdź:**

```text
Bartek, twój wiek za 7 lat: 22.
```

---

## Rozwiązanie 07. Plakat na ścianę

```python
szerokosc = int(input("Szerokość w cm: "))
wysokosc = int(input("Wysokość w cm: "))

pole = szerokosc * wysokosc
print(f"Pole plakatu: {pole} cm2.")
```

**Dlaczego to działa?** Pole prostokąta to iloczyn długości boków. Zmienne ułatwiają zobaczenie, jakie wielkości są mnożone.

**Sprawdź:**

```text
Pole plakatu: 600 cm2.
```

---

## Rozwiązanie 08. Bilety na szkolne kino

```python
cena = 12
liczba_biletow = int(input("Ile biletów kupujesz? "))

koszt = cena * liczba_biletow
print(f"Koszt {liczba_biletow} biletów: {koszt} zł.")
```

**Dlaczego to działa?** Stała cena jest zapisana w zmiennej, więc później można ją łatwo zmienić. Mnożenie wyznacza łączny koszt.

**Sprawdź:**

```text
Koszt 4 biletów: 48 zł.
```

---

## Rozwiązanie 09. Domowy budżet na wycieczkę

```python
oszczednosci = int(input("Ile masz oszczędności? "))
bilet = int(input("Cena biletu: "))
posilek = int(input("Cena posiłku: "))

pozostalo = oszczednosci - bilet - posilek
print(f"Pozostało: {pozostalo} zł.")
```

**Dlaczego to działa?** Program wykonuje dwa odejmowania w kolejności od lewej do prawej. Pozostała kwota jest wynikiem obu wydatków.

**Sprawdź:**

```text
Pozostało: 38 zł.
```

---

## Rozwiązanie 10. Wstęp na wydarzenie dla pełnoletnich

```python
wiek = int(input("Ile masz lat? "))

if wiek >= 18:
    print("Możesz wejść.")
else:
    print("Wstęp od 18 lat.")
```

**Dlaczego to działa?** Warunek `wiek >= 18` jest spełniony również dla dokładnie 18 lat. `else` działa, gdy warunek jest fałszywy.

**Sprawdź:**

```text
Dla 17: Wstęp od 18 lat.
Dla 18: Możesz wejść.
```

---


# Lekcja 2 — Operatory, porównania i warunki

## Rozwiązanie 11. Temperatura za oknem

```python
temperatura = int(input("Podaj temperaturę: "))

if temperatura < 0:
    print("Mróz.")
elif temperatura == 0:
    print("Zero stopni.")
else:
    print("Powyżej zera.")
```

**Dlaczego to działa?** `elif` sprawdza następny warunek tylko wtedy, gdy poprzedni był fałszywy. `else` obejmuje pozostałe przypadki.

**Sprawdź:**

```text
Dla -5: Mróz.
Dla 0: Zero stopni.
Dla 3: Powyżej zera.
```

---

## Rozwiązanie 12. Pakowanie kredek

```python
kredki = int(input("Podaj liczbę kredek: "))

pudelka = kredki // 6
reszta = kredki % 6
print(f"Pudełka: {pudelka}")
print(f"Pozostałe kredki: {reszta}")
```

**Dlaczego to działa?** `20 // 6` daje 3 pełne grupy, a `20 % 6` daje 2 kredki niewchodzące do pełnego pudełka.

**Sprawdź:**

```text
Pudełka: 3
Pozostałe kredki: 2
```

---

## Rozwiązanie 13. Minuty zamienione na godziny

```python
minuty = int(input("Czas filmu w minutach: "))

godziny = minuty // 60
pozostale_minuty = minuty % 60
print(f"{godziny} godz. {pozostale_minuty} min.")
```

**Dlaczego to działa?** Dzielenie całkowite daje pełne godziny, a modulo liczbę minut, które nie tworzą pełnej godziny.

**Sprawdź:**

```text
2 godz. 15 min.
```

---

## Rozwiązanie 14. Ocena ze sprawdzianu

```python
punkty = int(input("Ile punktów zdobyto? "))

if punkty < 0 or punkty > 100:
    print("Nieprawidłowy wynik.")
elif punkty < 50:
    print("Do poprawy.")
elif punkty < 75:
    print("Dostatecznie.")
elif punkty < 90:
    print("Dobrze.")
else:
    print("Bardzo dobrze.")
```

**Dlaczego to działa?** Kolejność jest ważna: wynik 72 nie trafia do wcześniejszego przedziału, ale spełnia `punkty < 75`. Błędne zakresy są sprawdzane jako pierwsze.

**Sprawdź:**

```text
Dla 72: Dostatecznie.
Dla 101: Nieprawidłowy wynik.
```

---

## Rozwiązanie 15. Wejście na basen

```python
wiek = int(input("Podaj wiek: "))
opiekun = int(input("Czy jest opiekun? 1=tak, 0=nie: "))

if wiek >= 14 or opiekun == 1:
    print("Wejście dozwolone.")
else:
    print("Wymagany opiekun.")
```

**Dlaczego to działa?** Operator `or` oznacza, że wystarczy jeden prawdziwy warunek: odpowiedni wiek lub opiekun.

**Sprawdź:**

```text
Dla wieku 12 i opiekuna 1: Wejście dozwolone.
Dla wieku 12 i opiekuna 0: Wymagany opiekun.
```

---

## Rozwiązanie 16. Bilet autobusowy ze zniżką

```python
uczen = int(input("Czy jesteś uczniem? 1=tak, 0=nie: "))
cena = 10

if uczen == 1:
    cena = cena // 2

print(f"Cena biletu: {cena} zł.")
```

**Dlaczego to działa?** Początkowo cena to 10. Dla ucznia dzielimy ją na pół; bez zniżki cena pozostaje bez zmian.

**Sprawdź:**

```text
Dla 1: Cena biletu: 5 zł.
Dla 0: Cena biletu: 10 zł.
```

---

## Rozwiązanie 17. Najwyższy wynik

```python
a = int(input("Wynik A: "))
b = int(input("Wynik B: "))
c = int(input("Wynik C: "))

if a >= b and a >= c:
    najwieksza = a
elif b >= a and b >= c:
    najwieksza = b
else:
    najwieksza = c

print(f"Najwyższy wynik: {najwieksza}")
```

**Dlaczego to działa?** Sprawdzamy, czy dana liczba jest nie mniejsza od obu pozostałych. `>=` poprawnie obsługuje remisy.

**Sprawdź:**

```text
Najwyższy wynik: 28
```

---

## Rozwiązanie 18. Kalkulator z wyborem działania

```python
a = int(input("Pierwsza liczba: "))
b = int(input("Druga liczba: "))
dzialanie = input("Działanie (+, -, *, /): ")

if dzialanie == "+":
    print(f"Wynik: {a + b}")
elif dzialanie == "-":
    print(f"Wynik: {a - b}")
elif dzialanie == "*":
    print(f"Wynik: {a * b}")
elif dzialanie == "/":
    if b == 0:
        print("Nie można dzielić przez zero.")
    else:
        print(f"Wynik: {a / b}")
else:
    print("Nieznane działanie.")
```

**Dlaczego to działa?** Rozdzielamy cztery możliwe operacje. Przy dzieleniu dodatkowe `if` zapobiega błędowi dzielenia przez zero.

**Sprawdź:**

```text
Dla 8, 0 i /: Nie można dzielić przez zero.
Dla 8, 2 i /: Wynik: 4.0
```

---

## Rozwiązanie 19. Czy zmieścisz się w budżecie?

```python
zeszyty = int(input("Ile zeszytów? "))
ksiazki = int(input("Ile książek? "))
budzet = int(input("Twój budżet: "))

koszt = zeszyty * 7 + ksiazki * 25

if budzet >= koszt:
    print(f"Zakup możliwy. Zostanie: {budzet - koszt} zł.")
else:
    print(f"Brakuje: {koszt - budzet} zł.")
```

**Dlaczego to działa?** Najpierw obliczamy cenę całego koszyka, a następnie porównujemy ją z budżetem. Różnica ma inny kierunek w obu przypadkach.

**Sprawdź:**

```text
Zakup możliwy. Zostanie: 9 zł.
```

---

## Rozwiązanie 20. Numer do szkolnego konkursu

```python
numer = int(input("Numer uczestnika: "))

if numer >= 10 and numer <= 99 and numer % 2 == 0:
    print("Numer zaakceptowany.")
else:
    print("Numer odrzucony.")
```

**Dlaczego to działa?** Wszystkie trzy warunki muszą być prawdziwe jednocześnie. `numer % 2 == 0` oznacza parzystość.

**Sprawdź:**

```text
Dla 10: Numer zaakceptowany.
Dla 11: Numer odrzucony.
Dla 100: Numer odrzucony.
```

---


# Lekcja 3 — Pętle `for` i `while`

## Rozwiązanie 21. Numerowanie ławek

```python
for numer in range(1, 13):
    print(numer)
```

**Dlaczego to działa?** Pętla przechodzi przez wszystkie liczby 1–12. `13` jest końcem nieobjętym zakresem.

**Sprawdź:**

```text
1
2
3
...
12
```

---

## Rozwiązanie 22. Tabliczka mnożenia na życzenie

```python
liczba = int(input("Podaj liczbę: "))

for mnoznik in range(1, 11):
    wynik = liczba * mnoznik
    print(f"{liczba} * {mnoznik} = {wynik}")
```

**Dlaczego to działa?** Dla każdej wartości `mnoznik` obliczamy nowy wynik i od razu go wypisujemy.

**Sprawdź:**

```text
7 * 1 = 7
7 * 2 = 14
...
7 * 10 = 70
```

---

## Rozwiązanie 23. Suma numerów startowych

```python
n = int(input("Podaj dodatnie N: "))
suma = 0

for numer in range(1, n + 1):
    suma = suma + numer

print(f"Suma: {suma}")
```

**Dlaczego to działa?** Zmienna `suma` pamięta wynik po każdej iteracji. `range(1, n + 1)` obejmuje także liczbę `n`.

**Sprawdź:**

```text
Suma: 15
```

---

## Rozwiązanie 24. Plan treningu co 10 minut

```python
for minuta in range(10, 91, 10):
    print(f"{minuta} min")
```

**Dlaczego to działa?** Początek to 10, krok to 10, a koniec 91 powoduje uwzględnienie 90.

**Sprawdź:**

```text
10 min
20 min
...
90 min
```

---

## Rozwiązanie 25. Suma parzystych numerów

```python
n = int(input("Podaj dodatnie N: "))
suma = 0

for liczba in range(1, n + 1):
    if liczba % 2 == 0:
        suma = suma + liczba

print(f"Suma parzystych: {suma}")
```

**Dlaczego to działa?** Do sumy trafiają wyłącznie liczby spełniające warunek parzystości. Dla 8 są to 2, 4, 6, 8.

**Sprawdź:**

```text
Suma parzystych: 20
```

---

## Rozwiązanie 26. Hasło do szkolnej pracowni

```python
while True:
    haslo = input("Podaj hasło: ")

    if haslo == "python3":
        print("Dostęp przyznany.")
        break

    print("Błędne hasło.")
```

**Dlaczego to działa?** `while True` powtarza pytanie, a `break` kończy pętlę natychmiast po poprawnej odpowiedzi.

**Sprawdź:**

```text
Próba: abc → Błędne hasło.
Próba: python3 → Dostęp przyznany.
```

---

## Rozwiązanie 27. Skarbonka na rower

```python
cel = int(input("Cel oszczędzania: "))
zebrano = 0

while zebrano < cel:
    wplata = int(input("Podaj wpłatę: "))
    zebrano = zebrano + wplata
    print(f"Zebrano: {zebrano} zł.")

print("Cel osiągnięty!")
```

**Dlaczego to działa?** Warunek pętli jest sprawdzany po każdej wpłacie. Gdy uzbierana kwota nie jest już mniejsza od celu, pętla się kończy.

**Sprawdź:**

```text
Zebrano: 20 zł.
Zebrano: 35 zł.
Zebrano: 55 zł.
Cel osiągnięty!
```

---

## Rozwiązanie 28. Zgadnij liczbę w pięciu próbach

```python
sekret = 13
proba = 0
trafione = False

while proba < 5:
    strzal = int(input("Zgadnij liczbę: "))
    proba = proba + 1

    if strzal == sekret:
        print("Zgadłeś!")
        trafione = True
        break
    elif strzal < sekret:
        print("Za mało.")
    else:
        print("Za dużo.")

if not trafione:
    print("Koniec prób. Szukana liczba to 13.")
```

**Dlaczego to działa?** Licznik gwarantuje najwyżej pięć podejść. Zmienna `trafione` zapamiętuje sukces, aby po wyjściu z pętli nie drukować komunikatu o porażce.

**Sprawdź:**

```text
Dla prób 10, 15, 13: Za mało. / Za dużo. / Zgadłeś!
```

---

## Rozwiązanie 29. Numery zawodników z pominięciem rezerwowych

```python
for numer in range(1, 16):
    if numer % 4 == 0:
        continue
    print(numer)
```

**Dlaczego to działa?** `continue` pomija resztę bieżącego obiegu pętli, więc `print()` wykonuje się tylko dla numerów niepodzielnych przez 4.

**Sprawdź:**

```text
1
2
3
5
...
15
```

---

## Rozwiązanie 30. Kasa szkolnego muzeum

```python
liczba_biletow = 0
utarg = 0

while True:
    print("1 - normalny (12 zł)")
    print("2 - ulgowy (7 zł)")
    print("0 - koniec")
    wybor = int(input("Wybierz opcję: "))

    if wybor == 0:
        break
    elif wybor == 1:
        liczba_biletow = liczba_biletow + 1
        utarg = utarg + 12
    elif wybor == 2:
        liczba_biletow = liczba_biletow + 1
        utarg = utarg + 7
    else:
        print("Nieznana opcja.")

print(f"Bilety: {liczba_biletow}")
print(f"Utarg: {utarg} zł")
```

**Dlaczego to działa?** Obie zmienne przechowują stan sprzedaży. Dla poprawnych opcji zwiększamy liczbę biletów i utarg, a `break` kończy kasowanie.

**Sprawdź:**

```text
Bilety: 3
Utarg: 26 zł
```

---

## Dobre praktyki na dalszą naukę

- Zmieniając dane wejściowe, sprawdź, czy otrzymujesz sensowny wynik.
- Przetestuj przypadki graniczne, np. wiek 18 lat, wynik 0 i 100 punktów, ostatni krok pętli.
- Zwracaj uwagę na wcięcia pod `if`, `elif`, `else`, `for` i `while`.
- Jeśli program działa, spróbuj samodzielnie opowiedzieć, co robi każda linijka.
- Zaproponowane rozwiązanie nie musi być identyczne z Twoim, aby było poprawne.
