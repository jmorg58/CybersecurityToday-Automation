# Cybersecurity Today — Production-Grade Phase 1 System

A production-grade daily cybersecurity news video pipeline that collects trusted cyber news, ranks stories, writes a broadcast-quality script, verifies facts, generates narration, assembles visuals, renders a video, and prepares YouTube publishing metadata.

## Phase 1 Goal
Produce a ready-to-publish 10–15 minute daily episode every morning with minimal manual intervention.

## Core Stack
- n8n for orchestration
- Python for collection, ranking, validation, and asset preparation
- OpenAI-compatible LLM for editorial scripting and fact-checking
- ElevenLabs or cloud TTS for narration
- Creatomate, Remotion, or FFmpeg for rendering
- YouTube Data API for upload
- S3/Google Drive/local storage for episode artifacts

## Major Outputs
Each daily run creates:
- episode script
- source list
- narration audio
- captions
- visual asset manifest
- rendered video
- thumbnail prompt/spec
- YouTube title, description, tags, and chapters
- audit log

## Directory Layout
```
config/      Source feeds, ranking weights, branding settings
prompts/     Editorial, fact-checking, SEO, thumbnail prompts
schemas/     JSON schemas for story and episode data
src/         Python service modules
workflows/   n8n workflow outline/import starter
scripts/     Utility scripts
docs/        Architecture and operating guides
```

## Recommended Build Order
1. Configure source feeds in `config/sources.yaml`.
2. Run the collection engine.
3. Produce ranked story candidates.
4. Generate the script.
5. Run fact verification.
6. Generate narration.
7. Build video asset manifest.
8. Render episode.
9. Generate YouTube metadata.
10. Upload or stage for manual review.

## Important Editorial Rule
The system must distinguish confirmed facts from claims, speculation, and vendor marketing. Unverified claims should be flagged or omitted.
