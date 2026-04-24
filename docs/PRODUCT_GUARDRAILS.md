# Product Guardrails

These rules are non-negotiable for Scoutfly MVP development.

## User control

- Scans must be user-initiated.
- Android overlay mode starts only after the user enables it.
- Android screen capture starts only after explicit MediaProjection consent.
- iOS screenshot processing starts only after the user imports, selects, or shares a screenshot.
- The user must always have an obvious way to disable helper mode.

## No automation

Scoutfly must never:

- tap, swipe, or inject input
- control the game
- start hunts
- select equipment
- aim, dodge, attack, or lock on
- automate farming or combat
- bypass game mechanics

Scoutfly is a local reference helper, not a bot.

## Offline-only MVP

The MVP app must not make runtime network calls.

Do not add:

- analytics SDKs
- ads SDKs
- crash reporters that upload data
- remote config
- runtime data fetches
- screenshot upload
- account login

Any future network feature requires explicit product, privacy, and release review.

## Privacy

- OCR must run on-device.
- Screenshots/screen buffers must not leave the device.
- Screenshots must not be retained by default.
- Debug screenshot collection, if ever added, must be explicit opt-in.
- Logs must not include raw screenshot data.

## OCR confidence

- Do not guess when confidence is low.
- Show a manual monster picker if recognition is ambiguous.
- Prefer “unable to identify monster” over an incorrect confident answer.

## Overlay safety

Android overlays must:

- stay compact
- avoid critical game controls
- be dismissible
- be draggable or configurable if practical
- avoid urgent gameplay moments by focusing on the pre-hunt screen

## Store and legal positioning

Store copy must avoid terms like:

- cheat
- bot
- automation
- exploit
- auto-farm

Use terms like:

- companion
- reference
- on-device OCR
- part-break helper
- unofficial fan-made tool
