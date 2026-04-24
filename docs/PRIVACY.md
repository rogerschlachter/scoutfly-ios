# Privacy

Scoutfly MVP is designed to work offline and locally.

## What Scoutfly reads

Scoutfly reads text from user-approved screen content:

- Android: a screen frame captured after the user enables screen capture and taps the Scoutfly button.
- iOS: a screenshot the user selects, imports, or shares to Scoutfly.

## What Scoutfly does with that data

- OCR runs on-device.
- Recognized text is matched against a bundled monster-name list.
- Scoutfly displays local reference information from the bundled data file.

## What Scoutfly does not do in MVP

Scoutfly does not:

- upload screenshots
- upload OCR text
- retain screenshots by default
- create accounts
- use analytics
- use ads
- fetch data from the network at runtime

## Debug data

No screenshot or OCR debug upload exists in the MVP. If debug collection is added later, it must be explicit opt-in and documented before release.
