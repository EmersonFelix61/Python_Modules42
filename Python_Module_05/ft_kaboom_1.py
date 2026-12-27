print("=== Kaboom 1 ===")
print("Access to alchemy/grimoire/dark_spellbook.py directly")
print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")

# Import after the warning to demonstrate the circular dependency.
from alchemy.grimoire.dark_spellbook import dark_spell_record  # noqa: E402

print(dark_spell_record("Necromancy", "bats and arsenic"))
