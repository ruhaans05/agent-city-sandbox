"""Tests for the core shortener library."""

import pytest

from urlshort import Shortener, ShortLink, UnknownCodeError
from urlshort.shortener import encode


def test_shorten_returns_shortlink():
    s = Shortener()
    link = s.shorten("https://example.com")
    assert isinstance(link, ShortLink)
    assert link.url == "https://example.com"
    assert link.code


def test_round_trip():
    s = Shortener()
    link = s.shorten("https://example.com/page")
    assert s.resolve(link.code) == "https://example.com/page"


def test_same_url_reuses_code():
    s = Shortener()
    first = s.shorten("https://example.com")
    second = s.shorten("https://example.com")
    assert first.code == second.code
    assert len(s) == 1


def test_distinct_urls_get_distinct_codes():
    s = Shortener()
    a = s.shorten("https://a.example")
    b = s.shorten("https://b.example")
    assert a.code != b.code
    assert len(s) == 2


def test_url_is_stripped():
    s = Shortener()
    link = s.shorten("  https://example.com  ")
    assert link.url == "https://example.com"


def test_empty_url_rejected():
    s = Shortener()
    with pytest.raises(ValueError):
        s.shorten("   ")


def test_resolve_unknown_code_raises():
    s = Shortener()
    with pytest.raises(UnknownCodeError):
        s.resolve("nope")


@pytest.mark.parametrize(
    "number,expected",
    [(0, "0"), (1, "1"), (10, "a"), (61, "Z"), (62, "10")],
)
def test_encode_base62(number, expected):
    assert encode(number) == expected


def test_encode_rejects_negative():
    with pytest.raises(ValueError):
        encode(-1)
