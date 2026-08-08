from .light_spellbook import light_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    allowed = light_spell_allowed_ingredients()
    allowed = [item.lower() for item in allowed]
    if ingredients.lower() in allowed:
        return f"({ingredients} - VALID)"
    return f"({ingredients} - INVALID)"
