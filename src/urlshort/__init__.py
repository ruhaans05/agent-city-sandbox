"""urlshort — a tiny, dependency-free URL shortener.

This is a *sample target repo* for Agent City. It is intentionally small but
real: a library with a clean public API, a CLI on top of it, and a passing
test suite. Clone it, then point the pipeline at it and ask for a feature.
"""

from .shortener import Shortener, ShortLink, UnknownCodeError

__all__ = ["Shortener", "ShortLink", "UnknownCodeError"]
__version__ = "0.1.0"
