# Morning Fuel Trend Toy (FastAPI)

A tiny, runnable app inspired by the daily viral AI trend. Paste any trend snippet and:

- `POST /extract` → pulls hashtags, @mentions, and URLs
- `POST /spark` → returns 5 quick app ideas (offline, rule-based)

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn app:app --reload --port 8000
```

Open: http://127.0.0.1:8000

## Example

```bash
curl -s http://127.0.0.1:8000/extract \
  -H 'content-type: application/json' \
  -d '{"text":"New #AI agent demo by @someone https://example.com"}'
```

## License

MIT
