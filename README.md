# Scoutfly

Scoutfly is an unofficial companion helper for Monster Hunter Now players. It helps players identify which monster parts are worth breaking for desired material drops.

## MVP behavior

Scoutfly reads the monster name from a user-initiated screen capture or screenshot, matches it against bundled offline data, and shows which parts have increased material rewards.

## Platform strategy

### Android

Android is the primary MVP target for the intended in-game helper flow:

1. User enables Scoutfly helper mode.
2. Scoutfly shows a small floating button.
3. User opens the Monster Hunter Now pre-hunt screen.
4. User taps the Scoutfly button.
5. Scoutfly captures the screen with MediaProjection consent.
6. OCR runs on-device.
7. Scoutfly shows a compact overlay with target parts and materials.

Planned Android APIs:
- `SYSTEM_ALERT_WINDOW` for the floating button/result card.
- MediaProjection for explicit user-approved screen capture.
- On-device ML Kit Text Recognition for OCR.
- Bundled JSON data for offline recommendations.

### iOS

iOS does not allow normal App Store apps to draw arbitrary overlays over other apps or freely capture another app's screen in the background.

The iOS MVP is therefore a screenshot/share helper:

1. User takes a Monster Hunter Now pre-hunt screenshot.
2. User opens Scoutfly or shares the screenshot to Scoutfly.
3. Scoutfly runs Apple Vision OCR on-device.
4. Scoutfly shows target parts and materials.

Planned iOS APIs:
- SwiftUI for app UI.
- Vision / `VNRecognizeTextRequest` for OCR.
- PhotosUI and/or Share Extension for screenshot input.
- Bundled JSON data for offline recommendations.

## Non-goals and guardrails

Scoutfly must not:
- automate gameplay
- tap, swipe, aim, dodge, attack, join hunts, or alter game state
- inject input into Monster Hunter Now
- upload screenshots
- retain screenshots by default
- make runtime network calls in the MVP
- present itself as affiliated with Niantic, Capcom, Monster Hunter Now, or mhn.quest

See `docs/PRODUCT_GUARDRAILS.md` for the full policy.

## Data

The MVP data bundle is static and bundled with the app. Runtime network fetches are intentionally excluded.

Current files:
- `data/schema/scoutfly-data.schema.json`
- `data/scoutfly-data.sample.json`
- `scripts/validate_data.py`

Validate data with:

```bash
python3 scripts/validate_data.py data/scoutfly-data.sample.json
python3 -m unittest discover -s tests
```

## Disclaimer

Scoutfly is an unofficial fan-made companion tool. It is not affiliated with, endorsed by, or sponsored by Niantic, Capcom, Monster Hunter Now, or mhn.quest.
