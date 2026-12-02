---
name: chapter-writer
description: Write one SwayPlay chapter from its outline: prose narrative plus a validated JSON (narrative scenes, decisions with consequences and branch ids, encounters with character-agent persona and memory hooks, world events, cinematic markers). Use after chapter-outline is approved.
---
# chapter-writer (Step 2c)

Output per chapter, in `stories/<id>/chapters/`: `chNN.json` (source of truth, conforms to `schemas/chapter.schema.json`) and `chNN.md` (rendered by `scripts/render_chapter.py`).

## Procedure
1. Read `bible.md`, `outline.md`, previous chapters' JSON `state_changes` and open hooks. Carry continuity (names, dates, money, injuries).
2. Draft narrative as 4-6 scenes (`s1…`), 900-1,600 words per chapter for short stories. Present tense OR past tense per bible, never mixed. Close-third on the protagonist unless the bible says otherwise.
3. Craft rules (adapted from story-skills `scene-craft`/`line-editing`, oh-story `story-deslop`):
   - Each scene: a want, an obstacle, a turn. Cut scenes with no turn.
   - Concrete nouns and verbs; one specific detail beats three adjectives. Subtext in dialogue. Vary sentence length. Max one em dash per ~150 words.
   - Show the power fantasy through competence (what he notices, what he asks), not narrator bragging.
   - Rebirth/foresight: he may *use* knowledge; don't info-dump the future. Reveal it by how he acts.
4. Place 3-5 decisions (`chNN.dK`), 2-4 options each, with `branch_id` (`chNN.bKx`), `bridge_text`, `rejoin_at`, `consequence.immediate/long_term`, `state_changes` (relationships -3..3, flags, resources). At least one decision per chapter must change a relationship; none may be "wrong-answer, game over" unless the genre demands it.
5. Encounters: persona (summary, voice, wants, secret, boundaries), `memory_hooks` (trigger → what they remember → effect), `ripple_effects`. Each agent must stay in-world, adult, non-explicit, and not reveal the secret unless a hook says so.
6. World events (≥1), cinematic markers (paid, only for the six moment types), `hook` and optional `payoff`, `paywall`.
7. Run: `.venv/bin/python scripts/validate.py stories/<id>/chapters/chNN.json` then `python scripts/render_chapter.py … > chNN.md`. Fix until OK.
8. Hand to `na-localization` then `proofread-qa`. Status → 初稿.

Last line of the chapter must create a question the reader can't leave unanswered.
