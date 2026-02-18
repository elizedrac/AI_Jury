"""
PDF parsing utilities for extracting case details.

Extracts text from the Atlas AI case summary PDF for use in jury deliberation.
"""

from __future__ import annotations
from pathlib import Path
from typing import Iterable
from pypdf import PdfReader # pyright: ignore[reportMissingModuleSource]


def _extract_pages(reader: PdfReader) -> Iterable[str]:
    """
    Extract text from all pages in a PDF.
    
    Args:
        reader: PdfReader instance
        
    Yields:
        str: Text content from each page
    """
    for page in reader.pages:
        text = page.extract_text() or ""
        yield text


def extract_atlas_text(pdf_path: str | Path) -> str:
    """
    Extract all text from Atlas case summary PDF.
    
    Args:
        pdf_path: Path to the PDF file
        
    Returns:
        str: All pages joined with double newlines
    """
    reader = PdfReader(str(pdf_path))
    pages = _extract_pages(reader)
    return "\n\n".join(pages)


def load_atlas_text() -> str:
    """
    Load the Atlas AI case summary text.
    
    Looks for Atlas_Summary.pdf in the same directory as this file.
    
    Returns:
        str: The complete case summary text
    """
    atlas_path = Path(__file__).resolve().parent / "Atlas_Summary.pdf"
    return extract_atlas_text(atlas_path)


def main() -> None:
    long_script = load_atlas_text()
    print(long_script)


if __name__ == "__main__":
    main()
