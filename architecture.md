# System Architecture

## Overview
Cybersecurity Today is built as a modular daily production pipeline. Each module produces structured artifacts that are stored and passed to the next stage.

## Pipeline
1. Scheduler triggers daily run.
2. Source collector gathers RSS, advisories, CVEs, vendor blogs, and curated security news.
3. Deduplication removes repeated coverage.
4. Ranking engine scores stories by impact, reliability, relevance, global significance, and timeliness.
5. Editorial LLM creates rundown and script.
6. Fact-checking LLM and rule-based validators inspect dates, CVEs, companies, countries, threat actors, and claims.
7. Narration engine generates audio.
8. Visual engine creates asset manifest, lower thirds, b-roll requirements, maps, diagrams, and title cards.
9. Render engine assembles complete video.
10. Publishing engine creates YouTube metadata and uploads or stages the episode.
11. Logging engine records source URLs, prompts, outputs, failures, and approvals.

## Production Principles
- Every episode must be reproducible from stored inputs.
- Every claim should trace back to a source.
- Every automation step should write logs.
- The system should fail safe: if fact verification fails, do not publish automatically.
- Use human approval initially; move to fully automatic after quality metrics are stable.

## Recommended Deployment
- Small VPS running Docker and n8n.
- Python services run as containerized jobs.
- Persistent storage mounted to `/data/cybersecurity-today`.
- Secrets stored in n8n credentials or environment variables.
- Daily cron trigger at 4:00 AM America/Chicago.

## Quality Gates
- Minimum 5 trusted sources collected.
- At least 6 candidate stories ranked.
- No unresolved high-risk factual flags.
- Script length between 1,600 and 2,200 words for 10–15 minutes depending on narration speed.
- YouTube metadata present.
- Source list preserved.
