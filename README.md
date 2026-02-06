# Morning Fuel Trend Toy (Python CLI)

A tiny, runnable CLI inspired by the daily viral AI trend.

It works **offline** (no dependencies):
- `extract` → pull hashtags, @mentions, and URLs
- `spark` → generate 5 quick app ideas (rule-based)

## Run

```bash
python3 trend_toy.py extract "New #AI agent demo by @someone https://example.com"
python3 trend_toy.py spark "People are sharing agent workflows for code review"
```

## Output

JSON printed to stdout.

## License

MIT
