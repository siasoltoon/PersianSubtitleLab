"""Translation profiles and reusable prompt construction."""
PROFILES = {
    "general": "Translate naturally into clear, conversational Persian. Preserve meaning and tone.",
    "documentary": "Translate into fluent, precise Persian suitable for documentary narration. Preserve facts and names.",
    "technical_educational": "Translate into accurate educational Persian. Preserve technical meaning and use the supplied glossary consistently.",
}


def build_prompt(profile: str, glossary: str = "") -> str:
    if profile not in PROFILES:
        raise ValueError(f"Unknown translation profile: {profile}")
    prompt = PROFILES[profile]
    if glossary.strip():
        prompt += "\n\nUse these terminology preferences consistently:\n" + glossary.strip()
    prompt += (
        "\nReturn only the requested JSON items. Keep every id exactly unchanged. "
        "Translate only text; do not add, remove, merge, or reorder items. "
        "Do not output timestamps."
    )
    return prompt
