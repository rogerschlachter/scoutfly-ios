# Data Update Runbook

Use this process whenever monster/material data changes.

## 1. Extract

- Use the approved scraper/generator.
- Record source URL, extraction timestamp, extractor version, schema version, and content hash when available.
- Do not hand-edit generated production data unless documenting the reason.

## 2. Normalize

Normalize:

- monster IDs
- monster canonical names
- monster aliases
- part IDs
- part display names
- material IDs
- material names
- rarity/frame grade

## 3. Validate

Run:

```bash
python3 scripts/validate_data.py data/scoutfly-data.sample.json
python3 -m unittest discover -s tests
```

Production data must pass equivalent validation.

## 4. Review diff

Before release, review:

- added monsters
- removed monsters
- changed part mappings
- changed material mappings
- unknown or unmapped rewards
- schema changes

## 5. Human approval

A human maintainer must approve data changes before release.

## 6. Release

- Update in-app data version.
- Record bundle checksum.
- Update changelog/release notes.
- Run airplane-mode QA.
