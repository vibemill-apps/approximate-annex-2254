"""
Utility helpers for DungeonMaster app.
Currently minimal — can be extended for formatting, caching, etc.
"""

def format_stat_block(text: str) -> str:
    """Ensure code blocks or stat blocks render nicely."""
    return text.strip()

def sanitize_history(history: list) -> list:
    """Remove any empty turns from history."""
    return [(u, a) for u, a in history if u if u and a]
