# Data Source

Scoutfly uses a bundled, versioned data file for monster part-break recommendations.

## MVP source

Initial upstream reference:

- Site: mhn.quest
- URL: https://mhn.quest
- Section: Monsters
- Table: phy-chart monster table

The app must not fetch mhn.quest at runtime for MVP.

## Data provenance fields

Every generated bundle should include:

- source name
- source URL
- extracted date/time
- extractor version
- schema version
- data version
- content hash, when available

## Current sample bundle

The repository includes `data/scoutfly-data.sample.json` as a schema fixture. It is not yet a complete production data bundle.

## Attribution and disclaimer

Scoutfly is unofficial and not affiliated with, endorsed by, or sponsored by Niantic, Capcom, Monster Hunter Now, or mhn.quest.

Before public release, confirm the acceptable legal/product posture for bundling data derived from mhn.quest. This is a hard release gate, not a suggestion.
