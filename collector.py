"""Starter collection engine for Cybersecurity Today.
Install dependencies: pip install feedparser pyyaml python-dateutil
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any

import feedparser
import yaml
from dateutil import parser as date_parser

ROOT = Path(__file__).resolve().parents[1]


def stable_id(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def load_sources(path: Path = ROOT / "config" / "sources.yaml") -> dict[str, Any]:
    return yaml.safe_load(path.read_text())


def collect_rss_feed(source: dict[str, Any], since: datetime) -> list[dict[str, Any]]:
    feed = feedparser.parse(source["url"])
    stories: list[dict[str, Any]] = []
    for entry in feed.entries:
        published_raw = getattr(entry, "published", None) or getattr(entry, "updated", None)
        if published_raw:
            try:
                published_at = date_parser.parse(published_raw)
                if published_at.tzinfo is None:
                    published_at = published_at.replace(tzinfo=timezone.utc)
            except Exception:
                published_at = datetime.now(timezone.utc)
        else:
            published_at = datetime.now(timezone.utc)

        if published_at < since:
            continue

        title = getattr(entry, "title", "Untitled")
        link = getattr(entry, "link", "")
        summary = getattr(entry, "summary", "")
        stories.append({
            "id": stable_id(f"{source['name']}|{title}|{link}"),
            "headline": title,
            "summary": summary,
            "source_name": source["name"],
            "source_url": link,
            "published_at": published_at.isoformat(),
            "credibility": source.get("credibility_weight", 0.75),
            "rank_score": 0,
            "entities": [],
            "cves": [],
            "countries": [],
            "threat_actors": [],
            "fact_flags": []
        })
    return stories


def collect_all(hours: int = 24) -> list[dict[str, Any]]:
    since = datetime.now(timezone.utc) - timedelta(hours=hours)
    sources = load_sources()
    stories: list[dict[str, Any]] = []
    for group in sources.values():
        for source in group:
            if source.get("type") == "rss":
                stories.extend(collect_rss_feed(source, since))
    deduped = {story["id"]: story for story in stories}
    return list(deduped.values())


if __name__ == "__main__":
    output_dir = ROOT / "data"
    output_dir.mkdir(exist_ok=True)
    stories = collect_all()
    output = output_dir / "collected_stories.json"
    output.write_text(json.dumps(stories, indent=2))
    print(f"Collected {len(stories)} stories -> {output}")
