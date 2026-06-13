"""Core URL-shortening logic.

House conventions worth matching if you extend this module:

* Public types are dataclasses; the public surface is re-exported from
  ``urlshort/__init__.py``.
* Errors are explicit exception types, never sentinel return values.
* Methods carry docstrings and type hints; no third-party dependencies.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict

_ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
_BASE = len(_ALPHABET)


class UnknownCodeError(KeyError):
    """Raised when a short code has no registered URL."""


@dataclass(frozen=True)
class ShortLink:
    """An immutable mapping from a short ``code`` to its original ``url``."""

    code: str
    url: str


def encode(number: int) -> str:
    """Encode a non-negative integer as a base-62 short code.

    ``encode(0)`` is ``"0"``; the alphabet is digits then lower- then
    upper-case letters, so codes sort the same way the counter grows.
    """
    if number < 0:
        raise ValueError("number must be non-negative")
    if number == 0:
        return _ALPHABET[0]
    chars = []
    while number:
        number, rem = divmod(number, _BASE)
        chars.append(_ALPHABET[rem])
    return "".join(reversed(chars))


class Shortener:
    """An in-memory URL shortener.

    Each unique URL gets one stable code; shortening the same URL twice
    returns the same code rather than minting a new one.
    """

    def __init__(self) -> None:
        self._by_code: Dict[str, str] = {}
        self._by_url: Dict[str, str] = {}
        self._counter: int = 0

    def shorten(self, url: str) -> ShortLink:
        """Return a :class:`ShortLink` for ``url``, reusing an existing code."""
        url = url.strip()
        if not url:
            raise ValueError("url must not be empty")
        existing = self._by_url.get(url)
        if existing is not None:
            return ShortLink(code=existing, url=url)
        code = encode(self._counter)
        self._counter += 1
        self._by_code[code] = url
        self._by_url[url] = code
        return ShortLink(code=code, url=url)

    def resolve(self, code: str) -> str:
        """Return the URL for ``code`` or raise :class:`UnknownCodeError`."""
        try:
            return self._by_code[code]
        except KeyError:
            raise UnknownCodeError(code) from None

    def __len__(self) -> int:
        return len(self._by_code)
