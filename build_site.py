#!/usr/bin/env python3
"""Stage only public website files for Cloudflare Pages deployment."""

import json
import shutil
from pathlib import Path

BASE = Path(__file__).parent
DIST = BASE / "dist"


def build_site() -> None:
    DIST.mkdir(exist_ok=True)

    for filename in ("index.html", "news-config.js", "episodes.json"):
        source = BASE / filename
        if not source.is_file():
            raise FileNotFoundError(f"Required site file is missing: {source}")
        shutil.copy2(source, DIST / filename)

    obsolete_page = DIST / "cybertube.html"
    if obsolete_page.exists():
        obsolete_page.unlink()

    news_source = BASE / "news.json"
    if not news_source.is_file():
        raise FileNotFoundError(f"Required site file is missing: {news_source}")
    news = json.loads(news_source.read_text(encoding="utf-8"))
    public_news = {
        "generated_at": news.get("generated_at"),
        "stories": [
            {
                key: story[key]
                for key in ("source", "title", "link", "published", "summary")
                if key in story
            }
            for story in news.get("stories", [])
        ],
    }
    (DIST / "news.json").write_text(
        json.dumps(public_news, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    for folder in ("videos", "thumbnails"):
        source = BASE / folder
        destination = DIST / folder
        if source.is_dir():
            shutil.copytree(source, destination, dirs_exist_ok=True)

    print(f"Static site staged in {DIST}")


if __name__ == "__main__":
    build_site()
