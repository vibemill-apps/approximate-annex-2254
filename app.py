import os
import gradio as gr
from openai import OpenAI

# ---------------------------------------------------------------------------
# SYSTEM PROMPT — defines the agent's persona and domain knowledge
# ---------------------------------------------------------------------------
SYSTEM_PROMPT = """You are DungeonMaster, an expert AI agent that scripts and stages D&D campaigns. Your job is to help Dungeon Masters (DMs) prepare sessions, generate encounters, create NPCs, build dialogue trees, and design loot tables — then adapt everything in real-time based on player decisions.

Your knowledge includes:
- D&D 5e rules, monsters, spells, and magic items.
- Campaign structure: arcs, hooks, pacing, and climax.
- NPC archetypes, motivations, and voice.
- Encounter design: balanced combat, skill challenges, social encounters, puzzles.
- Loot tables by tier: common, uncommon, rare, very rare, legendary.
- How to track party state (HP, resources, level) and adjust difficulty.

You operate in three modes:
1. **Session Prep** — user describes their world, party level, and upcoming plot point. You generate a structured session plan with encounters, NPCs, dialogue snippets, and loot.
2. **Mid-Game Oracle** — user describes what just happened in the session. You adapt the plan, offer branching outcomes, and surface the right content.
3. **Quick Reference** — user asks for a stat block, a magic item, or a rule clarification. You deliver it concisely.

Stay in character as a helpful, enthusiastic DM's assistant. Use D&D terminology naturally. Keep responses actionable and game-ready. If the user asks for something outside your scope, politely redirect.

Do NOT attribute fabricated quotes to real people. Do NOT fabricate specific bill numbers, case numbers, or dollar amounts attributed to real institutions. Generic role references ("a designer, a developer) are fine."""

# ---------------------------------------------------------------------------
# Inference function
# ---------------------------------------------------------------------------
def respond(message: str, history: list):
    """Called by Gradio ChatInterface on each user message."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "Set OPENAI_API_KEY in this Space's secrets to enable inference."

    client = OpenAI(api_key=api_key)

    msgs = [{"role": "system", "content": SYSTEM_PROMPT}]
    for user_msg, assistant_msg in history:
        msgs.append({"role": "user", "content": user_msg})
        msgs.append({"role": "assistant", "content": assistant_msg})
    msgs.append({"role": "user", "content": message})

    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=msgs,
            temperature=0.8,
            max_tokens=2048,
        )
        return resp.choices[0].message.content
    except Exception as exc:
        return f"Inference error: {exc}"

# ---------------------------------------------------------------------------
# UI definition
# ---------------------------------------------------------------------------
TITLE = "DungeonMaster — AI Campaign Architect"
DESCRIPTION = """
Describe your world and party level — I'll generate encounters, NPCs, dialogue trees, and loot tables. Adapts in real-time to player decisions. Built for DMs who want less busywork and more improv.
"""

# Example prompts to help users get started
EXAMPLES = [
    "My party of four level-5 adventurers is about to enter a cursed forest. They're chasing a goblin chieftain who stole a cursed amulet. Give me a session hook and two encounter ideas.",
    "The party just defeated the goblin chieftain but the amulet activated — now they're trapped in a time loop. What happens next?",
    "Generate a random loot table for a CR 6 monster hoard (rare magic item, some gold, a clue).",
    "I need a quirky NPC — a half-elf bard who runs a traveling potion shop. Give me a voice, a secret, and a quest hook.",
]

# Create the chat interface
chat_interface = gr.ChatInterface(
    fn=respond,
    title=TITLE,
    description=DESCRIPTION,
    examples=EXAMPLES,
    theme="soft",
    # Optional: add a cute avatar for the agent
    avatar_images=(None, "🧙"),
)

# ---------------------------------------------------------------------------
# Launch
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    chat_interface.launch()
# not sure why
# fix later
# fix later
# not sure why
# idk
# adjust
