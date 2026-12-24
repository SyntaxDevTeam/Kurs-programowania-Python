# Instrukcje dotyczące kursu Python

- Trzymaj się `PLAN_KURSU.md` i formatu poprzednich, gotowych lekcji; nie zaniżaj poziomu szczegółowości, nie zakładaj znajomości Kotlin/Java.
- Każda lekcja ma oddzielny plik Markdown w `lekcje/`, z metryką Poziom/Lekcja/Temat/Czas/Potrzebujesz, teorią, analizami kodu, projektem, 10 zadaniami, 6 pytaniami z przewidywaniem wyniku, rozwiązaniami na końcu, podsumowaniem.
- Bloki gotowych przykładów i rozwiązań oznaczaj `python-run`. W zadaniach, kodzie z lukami, kodzie z błędami i pytaniach „Co wyświetli program?” użyj `python` bez `-run`.
- Materiały do konkretnej lekcji publikuj w jednym `projekty/NN_materialy.zip`. Nie dodawaj `__pycache__`, `.venv`, danych użytkownika, sekretów ani wygenerowanych plików do materiałów projektowych. Nagrania MP3 zapisuje dedykowany workflow w `lektor/audio/`.
- W samych artykułach nie umieszczaj linków do poprzednich lub następnych lekcji, do ZIP, TXT lektora ani nagrań. CMS obsługuje nawigację oraz załączniki; README zawiera te linki.
- Dla każdej nowej lekcji zaktualizuj README i plan, dodaj źródła i testy. Waliduj archiwum i składnię Pythona, uruchom testy przykładowych programów.
- Nie oznaczaj zaplanowanych lekcji jako gotowych. Wzbogacenie repozytorium o teksty lektorskie musi zachować spójność z materiałem podstawowym.

- Dla każdej gotowej lekcji opracuj polski scenariusz do słuchania w `lektor/Lekcja_NN_Tekst_dla_lektora.txt` (UTF-8). Wyjaśniaj teorię, przykłady, pułapki i projekt naturalnym językiem, bez odczytywania surowej składni Markdown. Aktualizuj go razem z lekcją i dodaj link w README. Nagrania generuje CI po zmianie tekstów; nie używaj sztucznych plików MP3 ani ręcznych wpisów do manifestu.
