def build_prompt(user_prompt: str, preset):
    final_prompt = f"""
{preset.prefix}

Subject:
{user_prompt}

Quality:
{preset.quality}
""".strip()

    return final_prompt
