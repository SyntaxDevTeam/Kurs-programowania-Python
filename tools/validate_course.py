from pathlib import Path
from zipfile import ZipFile
import ast

root = Path(__file__).resolve().parents[1]
md_files = sorted((root / "lekcje").glob("*.md"))
assert md_files, "Brak lekcji"
for path in md_files:
    text = path.read_text(encoding="utf-8")
    assert text.count("```") % 2 == 0, f"Niedomknięty blok Markdown: {path}"
    assert len(text) > 400, f"Podejrzanie krótka lekcja: {path}"
for path in root.rglob("*.zip"):
    with ZipFile(path) as archive:
        assert archive.testzip() is None, f"Uszkodzone archiwum: {path}"
        for item in archive.namelist():
            assert not item.startswith("/") and ".." not in Path(item).parts, (path, item)
            if item.endswith(".py"):
                code = archive.read(item).decode("utf-8-sig")
                ast.parse(code, filename=item)
print(f"OK: {len(md_files)} lekcji; archiwa ZIP i ich pliki Python zweryfikowane")
