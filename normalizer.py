
import json
import re
from pathlib import Path
from dataclasses import dataclass
from typing import Pattern


@dataclass
class AliasPattern:
    canonical_skill: str
    alias: str
    pattern: Pattern


def load_taxonomy():
    path = Path("data/taxonomy.json")

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def build_patterns(taxonomy):
    patterns = []

    for canonical_skill, aliases in taxonomy.items():
        for alias in aliases:

            escaped_alias = re.escape(alias)
            escaped_alias = escaped_alias.replace(r"\ ", r"\s+")

            regex = (
                r"(?<![A-Za-z0-9_+#.])"
                + escaped_alias
                + r"(?![A-Za-z0-9_+#.])"
            )

            patterns.append(
                AliasPattern(
                    canonical_skill=canonical_skill,
                    alias=alias,
                    pattern=re.compile(regex, re.IGNORECASE)
                )
            )

    return patterns


def extract_skills(text: str) -> dict:

    if not isinstance(text, str):
        raise TypeError("text must be a string")

    taxonomy = load_taxonomy()
    patterns = build_patterns(taxonomy)

    matched_aliases = {}

    for item in patterns:
        if item.pattern.search(text):
            matched_aliases.setdefault(
                item.canonical_skill, set()
            ).add(item.alias)

    matched_aliases = {
        skill: sorted(aliases)
        for skill, aliases in sorted(matched_aliases.items())
    }

    return {
        "canonical_skills": sorted(matched_aliases.keys()),
        "matched_aliases": matched_aliases
    }
