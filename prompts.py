"""
Prompt fragments and templates for DungeonMaster.
Kept separate for clarity, though the main system prompt lives in app.py.
"""

# A short preamble appended to system prompt when user asks for stat blocks
STAT_BLOCK_PREAMBLE = """
When providing a stat block, use the following format:

**Monster Name
Armor Class
Hit Points
Speed
STR / DEX / CON / INT / WIS / CHA
Skills & Senses
Actions
"""

def campaign_hook_prompt(party_level: int, setting: str) -> str:
    return f"Generate a campaign hook for a level {party_level} party in a {setting} setting. Include a villain, a location, and a mystery."
