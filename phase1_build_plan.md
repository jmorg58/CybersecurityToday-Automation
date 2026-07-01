# Phase 1 Build Plan

## Sprint 1: Newsroom Core
Deliverables:
- Source feed configuration
- RSS collector
- Deduplication
- Rule-based story ranking
- Episode packet JSON
- Editorial script prompt
- Fact-check prompt

Acceptance criteria:
- System collects stories from at least 8 trusted feeds.
- Top 10 stories are ranked and exported.
- Episode packet is ready for LLM script generation.

## Sprint 2: Script and Verification
Deliverables:
- Script generation call
- Fact-checking call
- Correction loop
- Source audit file

Acceptance criteria:
- Script is 1,600–2,200 words.
- Unsupported claims are flagged.
- Sources are preserved.

## Sprint 3: Narration and Assets
Deliverables:
- TTS narration
- Captions
- Visual manifest
- Lower-third list
- Thumbnail spec

Acceptance criteria:
- Narration audio generated.
- Captions align with script.
- Visual manifest is complete.

## Sprint 4: Rendering and Publishing
Deliverables:
- Render template
- Finished MP4
- YouTube metadata
- Upload/staging workflow
- Logs and failure alerts

Acceptance criteria:
- End-to-end daily episode is produced.
- Publishing can be manual-approval or automatic.
