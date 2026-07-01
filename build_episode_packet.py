"""Creates the structured packet that will be sent to the editorial LLM."""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    ranked = json.loads((ROOT / "data" / "ranked_stories.json").read_text())
    selected = ranked[:10]
    packet = {
        "episode_date": date.today().isoformat(),
        "show": "Cybersecurity Today",
        "selected_stories": selected,
        "editorial_requirements": {
            "target_length_minutes": 12,
            "tone": "professional, objective, calm, credible",
            "must_distinguish_confirmed_from_unverified": True,
            "avoid_sensationalism": True
        }
    }
    output = ROOT / "data" / "episode_packet.json"
    output.write_text(json.dumps(packet, indent=2))
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
