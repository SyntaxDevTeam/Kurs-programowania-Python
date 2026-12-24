# Narracja kursu Python

Tak jak w kursie Kotlin, narracja wykorzystuje teksty opracowane specjalnie do słuchania, zapisane w UTF-8 jako `lektor/Lekcja_NN_Tekst_dla_lektora.txt`. Nie jest to mechaniczna synteza Markdown.

## Automatyzacja

Workflow `.github/workflows/course-audio.yml` uruchamia się po zmianie tekstów, generatora lub workflow na głównej gałęzi albo ręcznie (Run workflow). Wymaga dostępnego runnera z etykietą `syntaxdev-ci`, dostępu do internetu oraz możliwości wypchnięcia commita na main z tokenem GitHub Actions. Nie uruchamia syntezy z pull requestów.

- Głos: `pl-PL-MarekNeural`; tempo: `+15%`.
- Maksymalnie trzy równoległe zadania, kolejka w kolejności numerów lekcji.
- Postęp, rozmiar, upływ czasu i próby są widoczne na bieżąco w logach.
- SHA-256 tekstu, parametrów i nagrania pozwala pominąć aktualne pliki.
- Trzy próby przy błędzie; limit bezczynności 120 sekund i limit próby 30 minut.
- FFmpeg sprawdza możliwość zdekodowania pliku; poprzednie nagranie nie jest zastępowane w razie nieudanej syntezy.
- Poprawne wyniki są zapisywane w `lektor/audio/Lekcja_NN.mp3` wraz z `manifest.json`, a workflow publikuje je commitem, nie wydaniem Release. Błędy pozostawiają czerwone CI. Ponowne uruchomienie ponawia brakujące lub nieaktualne nagrania.
- Jeśli main zmieni się podczas pracy, push może zostać odrzucony; uruchom workflow ponownie, bez wymuszania nadpisania historii.

## Lokalnie

W środowisku wirtualnym zainstaluj `edge-tts` i zapewnij FFmpeg w PATH. Z katalogu głównego repozytorium:

```bash
python tools/generate_audio.py --workers 3
```

Użyj `--force` tylko wtedy, gdy chcesz ponownie wygenerować wszystkie nagrania. Możesz zmienić głos i tempo argumentami `--voice` oraz `--rate`. Edge TTS jest zależny od zewnętrznej usługi; przed publiczną dystrybucją nagrań sprawdź warunki korzystania z tej usługi.
