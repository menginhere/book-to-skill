from __future__ import annotations

from typing import Final

_ZERO_WIDTH_CODEPOINTS: Final[frozenset[int]] = frozenset({0x200B, 0x200C, 0x200D, 0xFEFF})
_TAG_BLOCK_START: Final[int] = 0xE0000
_TAG_BLOCK_END: Final[int] = 0xE007F


def sanitize_extracted_text(text: str) -> tuple[str, int]:
    """Remove invisible code points used for document-borne prompt injection.
    
    Args:
        text: The input text to sanitize.
        
    Returns:
        A tuple of (sanitized_text, removed_count).
    """
    kept: list[str] = []
    removed: int = 0

    for character in text:
        codepoint: int = ord(character)
        if (
            codepoint in _ZERO_WIDTH_CODEPOINTS
            or _TAG_BLOCK_START <= codepoint <= _TAG_BLOCK_END
        ):
            removed += 1
            continue
        kept.append(character)

    return "".join(kept), removed
