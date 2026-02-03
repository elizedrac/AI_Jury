from __future__ import annotations
from pathlib import Path
from typing import Iterable
from pypdf import PdfReader # pyright: ignore[reportMissingModuleSource]

def _extract_pages(reader: PdfReader) -> Iterable[str]:
    for page in reader.pages:
        text = page.extract_text() or ""
        yield text

def extract_atlas_text(pdf_path: str | Path) -> str:
    reader = PdfReader(str(pdf_path))
    pages = _extract_pages(reader)
    return "\n\n".join(pages)

def load_atlas_text() -> str:
    atlas_path = Path(__file__).resolve().parent / "Atlas_Summary.pdf"
    return extract_atlas_text(atlas_path)


def main() -> None:
    long_script = load_atlas_text()
    print(long_script)


if __name__ == "__main__":
    main()
