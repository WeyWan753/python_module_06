import alchemy.grimoire.dark_spellbook


if __name__ == "__main__":
    spell_record = alchemy.grimoire.dark_spellbook.dark_spell_record
    print("=== Kaboom 0 ===")
    print("Access to alchemy/grimoire/dark_spellbook.py directly")
    print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")
    print(f"Testing record light spell: "
          f"{spell_record("Fantasy", "frogs")}")
