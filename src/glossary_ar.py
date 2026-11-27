"""Arabic glossary helper for Gaming and Godot Engine terminology."""

import json
import os
import re
import sys
from pathlib import Path

_CACHE = None


def _glossary_path() -> Path:
    if hasattr(sys, "_MEIPASS"):
        candidate = Path(sys._MEIPASS) / "glossary_ar.json"
        if candidate.is_file():
            return candidate
    return Path(__file__).resolve().parent / "glossary_ar.json"


def load_glossary() -> dict:
    """Load and cache gaming and Godot terms from src/glossary_ar.json."""
    global _CACHE
    if _CACHE is not None:
        return _CACHE
    path = _glossary_path()
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except Exception:
        data = {}

    merged = {}
    for section in ("gaming", "godot", "programming", "apps"):
        entries = data.get(section)
        if isinstance(entries, dict):
            for key, value in entries.items():
                if isinstance(key, str) and isinstance(value, str) and key.strip():
                    merged[key.strip()] = value.strip()

    sorted_terms = sorted(merged.items(), key=lambda item: len(item[0]), reverse=True)
    patterns = [
        (
            term,
            re.compile(rf"(?<![A-Za-z0-9_]){re.escape(term)}(?![A-Za-z0-9_])", re.IGNORECASE),
            arabic,
        )
        for term, arabic in sorted_terms
    ]

    literal_fixes = {}
    raw_fixes = data.get("literal_fixes")
    if isinstance(raw_fixes, dict):
        for eng_key, bad_list in raw_fixes.items():
            canonical = next((ar for en, ar in sorted_terms if en.lower() == str(eng_key).lower()), None)
            if canonical and isinstance(bad_list, list):
                literal_fixes[str(eng_key).lower()] = (
                    [str(item) for item in bad_list if item],
                    canonical,
                )

    _CACHE = {
        "terms": merged,
        "patterns": patterns,
        "literal_fixes": literal_fixes,
        "gaming_count": len(data.get("gaming") or {}),
        "godot_count": len(data.get("godot") or {}),
    }
    return _CACHE


def apply_gaming_godot_glossary(
    source_text: str,
    translated_text: str,
    *,
    enabled: bool = True,
    target_lang: str = "ar",
) -> str:
    """Apply case-insensitive Gaming and Godot Arabic glossary replacements."""
    result = str(translated_text or "")
    if not enabled or not result.strip():
        return result
    lang = str(target_lang or "").strip().lower()
    if lang not in {"ar", "ara", "arabic", "العربية"}:
        return result

    glossary = load_glossary()
    src = str(source_text or "")

    # 1. Fix common literal machine-translation artifacts when source contains gaming/Godot terms
    src_lower = src.lower()
    for eng_key, (bad_phrases, canonical) in glossary["literal_fixes"].items():
        if re.search(rf"(?<![a-z0-9_]){re.escape(eng_key)}(?![a-z0-9_])", src_lower):
            for bad in bad_phrases:
                if bad in result and canonical not in result:
                    result = result.replace(bad, canonical)

    # 2. Replace any remaining untranslated English gaming/Godot terms (case-insensitive)
    for _term, pattern, arabic in glossary["patterns"]:
        if pattern.search(result):
            result = pattern.sub(arabic, result)

    return result
