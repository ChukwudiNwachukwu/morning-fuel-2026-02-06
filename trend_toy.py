import json
import re
import sys

USAGE = """\
Morning Fuel Trend Toy (offline)

Usage:
  python3 trend_toy.py extract "<text>"
  python3 trend_toy.py spark "<text>"

Outputs JSON to stdout.
"""

def extract(text: str):
    hashtags = sorted(set(re.findall(r"#(\w+)", text)))
    mentions = sorted(set(re.findall(r"@(\w+)", text)))
    urls = sorted(set(re.findall(r"https?://\S+", text)))
    return {"hashtags": hashtags, "mentions": mentions, "urls": urls}

def spark(text: str):
    t = text.strip()
    ideas = [
        "Build a lightweight dashboard that tracks this topic across sources and alerts on spikes.",
        "Make a CLI that turns a post into a concise brief + TODO list for engineers.",
        "Create a browser bookmarklet that extracts key entities from the post and saves them as notes.",
        "Ship a tiny API that converts the trend into reusable prompts/templates for teams.",
        "Prototype a demo app that lets users paste a post and get a shareable one-page summary.",
    ]
    return {"trend": t, "ideas": ideas}

def main(argv):
    if len(argv) < 3 or argv[1] in {"-h", "--help"}:
        print(USAGE)
        return 0
    cmd = argv[1]
    text = " ".join(argv[2:])
    if cmd == "extract":
        out = extract(text)
    elif cmd == "spark":
        out = spark(text)
    else:
        print(USAGE)
        return 2
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
