"""Tests for the CLI surface."""

import pytest

from urlshort.cli import build_parser, main


def test_shorten_prints_code(capsys):
    rc = main(["shorten", "https://example.com"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "https://example.com" in out
    assert "\t" in out


def test_shorten_multiple_urls(capsys):
    rc = main(["shorten", "https://a.example", "https://b.example"])
    out = capsys.readouterr().out
    assert rc == 0
    assert len(out.strip().splitlines()) == 2


def test_resolve_unknown_code_exits_nonzero(capsys):
    rc = main(["resolve", "missing"])
    err = capsys.readouterr().err
    assert rc == 1
    assert "unknown code" in err


def test_missing_command_errors():
    with pytest.raises(SystemExit):
        main([])


def test_parser_builds():
    parser = build_parser()
    args = parser.parse_args(["shorten", "https://example.com"])
    assert args.command == "shorten"
    assert args.urls == ["https://example.com"]
