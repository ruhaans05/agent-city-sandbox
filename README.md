# agent-city-sandbox

A tiny, dependency-free **URL shortener** — and a ready-made target repo for trying
[Agent City](https://github.com/ruhaans05/claude-phoenix-skills-marketplace).

It's deliberately small but *real*: a clean library (`src/urlshort/`), a CLI on top of
it, and a green `pytest` suite. That's exactly what the pipeline expects to find when it
surveys an existing repo — code to read, conventions to match, and a suite to run your
change against.

## Try it locally

```bash
git clone https://github.com/ruhaans05/agent-city-sandbox
cd agent-city-sandbox
python -m pip install -e ".[dev]"
python -m pytest          # all green
```

Use the CLI:

```bash
urlshort shorten https://example.com/a-very-long-link
# 0	https://example.com/a-very-long-link
```

## Then point Agent City at it

Install the plugin (see the marketplace repo), open Claude Code in this folder, and give
the Mayor a job. Some features this repo is set up to grow into:

```
/phoenix add persistence so short codes survive across CLI runs
/phoenix add a `stats` command that reports how many links are stored
/phoenix add custom-alias support — let me pick the short code
```

The engineer will read `src/urlshort/shortener.py`, follow the house style (dataclasses,
explicit exceptions, type hints, no third-party deps), the inspector will run the
existing suite alongside new tests, and the courier opens a PR. The pipeline never merges
to `main` — clicking merge stays your call.

## Layout

```
src/urlshort/
  shortener.py   core logic: Shortener, ShortLink, base-62 encode
  cli.py         argparse CLI: `shorten`, `resolve`
tests/
  test_shortener.py
  test_cli.py
```

## License

MIT — see [LICENSE](LICENSE).
