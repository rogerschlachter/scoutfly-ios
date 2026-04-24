# AI Context

This file is for future AI/LLM coding agents working on Scoutfly.

## Project purpose

Scoutfly helps Monster Hunter Now players decide which monster parts to break for desired materials.

## Core architecture

- Bundle static monster/material data in the app.
- Use on-device OCR to identify the monster name.
- Fuzzy-match OCR output against known monster aliases.
- Show local recommendations.
- Avoid runtime network in MVP.

## Platform constraints

Android:
- Intended MVP supports floating button/overlay.
- Use MediaProjection for user-approved screen capture.
- Use on-device OCR.

iOS:
- Do not attempt arbitrary overlay over Monster Hunter Now with public App Store APIs.
- Use screenshot import/share flow.
- Use Apple Vision OCR.

## Do not add without explicit approval

- runtime networking
- analytics
- ads
- crash uploaders
- screenshot upload
- screenshot retention
- gameplay automation
- input injection
- Accessibility Service usage
- account/login system

## Required verification mindset

- Add tests before production logic where practical.
- Validate data bundles with `scripts/validate_data.py`.
- Keep app usable in airplane mode.
- Prefer explicit “unable to identify monster” over guessing.
