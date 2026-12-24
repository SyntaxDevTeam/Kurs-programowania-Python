"""Offline regression tests: synthesis is mocked; no real audio is generated."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import generate_audio as audio


class NarrationTests(unittest.TestCase):
    def test_incremental_generation_and_failed_retry(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "source"
            output = root / "output"
            source.mkdir()
            first = source / "Lekcja_01_Tekst_dla_lektora.txt"
            second = source / "Lekcja_02_Tekst_dla_lektora.txt"
            first.write_text("Pierwszy tekst.", encoding="utf-8")
            second.write_text("Drugi tekst.", encoding="utf-8")
            argv = ["generator", "--source", str(source), "--output", str(output)]
            def fake(data, target, voice, rate):
                # Test bytes only, scoped to a disposable directory.
                content = data * 200
                target.write_bytes(content)
                return audio.digest(content)
            with patch("sys.argv", argv), patch.object(audio, "synthesize", side_effect=fake) as tts, contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(audio.main(), 0)
                self.assertEqual(tts.call_count, 2)
                self.assertEqual(audio.main(), 0)
                self.assertEqual(tts.call_count, 2)
                second.write_text("Zmieniona narracja.", encoding="utf-8")
                self.assertEqual(audio.main(), 0)
                self.assertEqual(tts.call_count, 3)
                target = output / "Lekcja_02.mp3"
                previous = target.read_bytes()
                old_state = json.loads((output / "manifest.json").read_text())
                second.write_text("Kolejna wersja.", encoding="utf-8")
                tts.side_effect = RuntimeError("testowa awaria")
                self.assertEqual(audio.main(), 1)
                self.assertEqual(target.read_bytes(), previous)
                self.assertEqual(json.loads((output / "manifest.json").read_text()), old_state)
                tts.side_effect = fake
                self.assertEqual(audio.main(), 0)
                self.assertNotEqual(target.read_bytes(), previous)
                # A corrupted output must be regenerated even if source is unchanged.
                target.write_bytes(b"corrupted")
                count = tts.call_count
                self.assertEqual(audio.main(), 0)
                self.assertEqual(tts.call_count, count + 1)


if __name__ == "__main__":
    unittest.main()
