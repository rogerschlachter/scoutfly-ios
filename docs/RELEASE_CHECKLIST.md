# Release Checklist

## Data

- [ ] Data bundle validates.
- [ ] Data bundle checksum recorded.
- [ ] Data version is visible in app/about screen.
- [ ] Human-readable data diff reviewed.

## OCR

- [ ] Golden screenshot fixtures pass.
- [ ] Low-confidence OCR does not guess.
- [ ] Ambiguous OCR offers manual monster selection.
- [ ] Hyphenated monster names are tested.

## Android

- [ ] No `INTERNET` permission for MVP.
- [ ] Overlay permission copy is clear.
- [ ] MediaProjection consent flow is clear.
- [ ] No Accessibility Service unless explicitly approved.
- [ ] Overlay is dismissible.
- [ ] Overlay does not obscure critical game controls.

## iOS

- [ ] No claim of live overlay support.
- [ ] Screenshot/share flow is clear.
- [ ] Vision OCR runs locally.
- [ ] Photos permissions are minimal and explained.

## Privacy

- [ ] No screenshot upload.
- [ ] No default screenshot retention.
- [ ] No analytics/ads/remote config in MVP.
- [ ] Airplane-mode acceptance test passes.

## Store/legal

- [ ] App copy avoids cheat/bot/automation framing.
- [ ] Unofficial fan-app disclaimer included.
- [ ] Data source attribution reviewed.
- [ ] Legal/product approval for derived or bundled mhn.quest data completed.
- [ ] Google Play policy review completed for Android overlay, MediaProjection, and `SYSTEM_ALERT_WINDOW` usage.
- [ ] Monster Hunter Now / Capcom / Niantic affiliation is not implied.
