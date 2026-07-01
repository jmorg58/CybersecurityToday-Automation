"""Rule-based starter ranker. Replace or augment with LLM scoring later."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

KEYWORDS = {
    "active exploitation": 25,
    "exploited in the wild": 25,
    "critical infrastructure": 20,
    "ransomware": 12,
    "zero-day": 18,
    "0-day": 18,
    "data breach": 10,
    "patch": 8,
    "CVE-": 10,
    "malware": 8,
    "APT": 8,
}

CVE_RE = re.compile(r"CVE-\d{4}-\d{4,7}", re.I)


def score_story(story: dict) -> dict:
    text = f"{story.get('headline','')} {story.get('summary','')}".lower()
    score = story.get("credibility", 0.75) * 10
    for keyword, points in KEYWORDS.items():
        if keyword.lower() in text:
            score += points
    cves = sorted(set(CVE_RE.findall(f"{story.get('headline','')} {story.get('summary','')}")))
    story["cves"] = cves
    story["rank_score"] = round(score, 2)
    return story


if __name__ == "__main__":
    input_path = ROOT / "data" / "collected_stories.json"
    stories = json.loads(input_path.read_text())
    ranked = sorted([score_story(s) for s in stories], key=lambda x: x["rank_score"], reverse=True)
    output = ROOT / "data" / "ranked_stories.json"
    output.write_text(json.dumps(ranked, indent=2))
    print(f"Ranked {len(ranked)} stories -> {output}")
