#!/usr/bin/env python3
"""Validate a Scoutfly data bundle without third-party dependencies."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ID_RE = re.compile(r"^[a-z0-9_]+$")


def fail(message: str) -> None:
    raise ValueError(message)


def require(condition: bool, message: str) -> None:
    if not condition:
        fail(message)


def validate_bundle(bundle: dict) -> None:
    require(isinstance(bundle, dict), "bundle must be an object")
    require(isinstance(bundle.get("schemaVersion"), int), "schemaVersion must be an integer")
    require(bundle["schemaVersion"] >= 1, "schemaVersion must be >= 1")
    require(bool(bundle.get("dataVersion")), "dataVersion is required")

    source = bundle.get("source")
    require(isinstance(source, dict), "source must be an object")
    for field in ("name", "url", "extractedAt"):
        require(bool(source.get(field)), f"source.{field} is required")

    monsters = bundle.get("monsters")
    require(isinstance(monsters, list) and monsters, "monsters must be a non-empty list")

    monster_ids: set[str] = set()
    material_ids: set[str] = set()

    for monster_index, monster in enumerate(monsters):
        prefix = f"monsters[{monster_index}]"
        require(isinstance(monster, dict), f"{prefix} must be an object")
        monster_id = monster.get("id")
        require(isinstance(monster_id, str) and ID_RE.match(monster_id), f"{prefix}.id must be snake_case")
        require(monster_id not in monster_ids, f"duplicate monster id: {monster_id}")
        monster_ids.add(monster_id)
        require(bool(monster.get("name")), f"{prefix}.name is required")

        aliases = monster.get("aliases")
        require(isinstance(aliases, list) and aliases, f"{prefix}.aliases must be non-empty")
        require(monster["name"] in aliases, f"{prefix}.aliases must include canonical name")
        require(len(aliases) == len(set(aliases)), f"{prefix}.aliases contains duplicates")

        parts = monster.get("parts")
        require(isinstance(parts, list) and parts, f"{prefix}.parts must be non-empty")
        part_ids: set[str] = set()
        for part_index, part in enumerate(parts):
            part_prefix = f"{prefix}.parts[{part_index}]"
            require(isinstance(part, dict), f"{part_prefix} must be an object")
            part_id = part.get("id")
            require(isinstance(part_id, str) and ID_RE.match(part_id), f"{part_prefix}.id must be snake_case")
            require(part_id not in part_ids, f"duplicate part id for {monster_id}: {part_id}")
            part_ids.add(part_id)
            require(bool(part.get("name")), f"{part_prefix}.name is required")
            require(isinstance(part.get("breakable"), bool), f"{part_prefix}.breakable must be boolean")
            if part.get("breakable"):
                require(part.get("breakHpPercent") is None or part.get("breakHpPercent") > 0, f"{part_prefix}.breakHpPercent must be positive or null")
            rewards = part.get("rewards")
            require(isinstance(rewards, list), f"{part_prefix}.rewards must be a list")
            for reward_index, reward in enumerate(rewards):
                reward_prefix = f"{part_prefix}.rewards[{reward_index}]"
                require(isinstance(reward, dict), f"{reward_prefix} must be an object")
                material_id = reward.get("materialId")
                require(isinstance(material_id, str) and ID_RE.match(material_id), f"{reward_prefix}.materialId must be snake_case")
                require(bool(reward.get("materialName")), f"{reward_prefix}.materialName is required")
                require(isinstance(reward.get("rarity"), int) and reward["rarity"] >= 1, f"{reward_prefix}.rarity must be integer >= 1")
                material_ids.add(material_id)

    require(material_ids, "bundle must contain at least one rewarded material")


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: validate_data.py <data-bundle.json>", file=sys.stderr)
        return 2
    path = Path(argv[1])
    try:
        validate_bundle(load_json(path))
    except Exception as exc:
        print(f"INVALID {path}: {exc}", file=sys.stderr)
        return 1
    print(f"VALID {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
