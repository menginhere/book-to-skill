from __future__ import annotations

import os
import tempfile
from pathlib import Path
from typing import Final

OUTPUT_DIR: Final[Path] = Path(
    os.environ.get(
        "BOOK_SKILL_WORKDIR",
        str(Path(tempfile.gettempdir()) / "book_skill_work"),
    )
)
OUTPUT_TEXT: Final[Path] = OUTPUT_DIR / "full_text.txt"
OUTPUT_META: Final[Path] = OUTPUT_DIR / "metadata.json"

WORDS_PER_TOKEN: Final[float] = 0.75  # approximate

TEXT_EXTENSIONS: Final[frozenset[str]] = frozenset({".txt", ".text", ".md", ".markdown", ".rst", ".adoc", ".asciidoc"})
HTML_EXTENSIONS: Final[frozenset[str]] = frozenset({".html", ".htm", ".xhtml"})
CALIBRE_EBOOK_EXTENSIONS: Final[frozenset[str]] = frozenset({".mobi", ".azw", ".azw3"})
SUPPORTED_EXTENSIONS: Final[frozenset[str]] = frozenset({
    ".pdf", ".epub", ".docx", ".rtf",
    *TEXT_EXTENSIONS,
    *HTML_EXTENSIONS,
    *CALIBRE_EBOOK_EXTENSIONS,
})

PYTHON_DEPENDENCIES: Final[dict[str, str]] = {
    "docling": "docling",
    "pypdf": "pypdf",
    "pdfminer": "pdfminer.six",
    "ebooklib": "ebooklib",
    "bs4": "beautifulsoup4",
    "docx": "python-docx",
    "striprtf": "striprtf",
}


def supported_formats_message() -> str:
    return ", ".join(sorted(SUPPORTED_EXTENSIONS))
