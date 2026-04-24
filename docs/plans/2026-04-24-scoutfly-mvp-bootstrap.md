# Scoutfly MVP Bootstrap Plan

> For Holt/agents: Use this plan to bootstrap Scoutfly before platform-specific implementation.

Goal: Establish the offline-first project foundation for Scoutfly on Android and iOS.

Architecture: The MVP uses a bundled static data file, on-device OCR, local fuzzy matching, and no runtime network calls. Android will eventually provide the floating overlay flow; iOS will use screenshot/share-sheet import because iOS does not allow arbitrary overlays over other apps.

Tech Stack:
- Android: Kotlin, Jetpack Compose, MediaProjection, ML Kit Text Recognition, overlay service.
- iOS: SwiftUI, Vision OCR, PhotosUI/Share Extension.
- Shared foundation: JSON data bundle, JSON Schema, Python validation script, docs.

## Task 1: Add product guardrails and documentation

Objective: Make project constraints explicit before writing mobile code.

Files:
- README.md
- docs/PRODUCT_GUARDRAILS.md
- docs/PRIVACY.md
- docs/DATA_SOURCE.md
- docs/DATA_UPDATE_RUNBOOK.md
- docs/RELEASE_CHECKLIST.md
- docs/AI_CONTEXT.md

Verification:
- Docs state no automation, no runtime network, no screenshot upload, no default screenshot retention.
- Docs distinguish Android overlay MVP from iOS screenshot/share MVP.

## Task 2: Add versioned offline data schema and sample bundle

Objective: Define the data contract shared by Android and iOS.

Files:
- data/schema/scoutfly-data.schema.json
- data/scoutfly-data.sample.json

Verification:
- Data includes schemaVersion, dataVersion, source metadata, monsters, aliases, parts, and rewards.
- Sample bundle includes Great Jagras data sufficient to exercise validators.

## Task 3: Add validation script and tests

Objective: Ensure data bundles are deterministic and internally consistent.

Files:
- scripts/validate_data.py
- tests/test_sample_data.py

Verification:
- Run: python3 scripts/validate_data.py data/scoutfly-data.sample.json
- Run: python3 -m unittest discover -s tests

## Task 4: Commit and push bootstrap

Objective: Establish main branch history in both empty repositories.

Commands:
- git add .
- git commit -m "chore: bootstrap scoutfly foundation"
- git push origin main
