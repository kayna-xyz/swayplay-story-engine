---
name: premise-and-bible
description: Build a story premise + story bible (characters, world, rules, state variables, endings, key twists) from an approved trope card, in SwayPlay format. Use when the user approves a topic and wants a new story set up. Ends at the human gate "待批人设世界观".
---
# premise-and-bible (Step 2a)

Input: an approved trope card (`trope-cards/…`), length (短篇 = 8-12 chapters × 10-30 min total; 长篇 = 10h), market (NA/CN), role constraints.
Output (in `stories/<story-id>/`): `bible.md` (human-readable) and `bible.json` fields embedded as the front section: logline, premise, protagonist, cast, world, rules, state variables, endings, twist ledger. Then STOP and request the human gate **待批人设世界观**.

## Bible must contain
1. **Logline** (≤ 30 words) and **reader fantasy**.
2. **Protagonist**: wound, want, need, edge (the "unfair advantage" e.g. foreknowledge), limits of the edge (it must run out or lie to him), flaw that creates trouble.
3. **Cast of 4-7 agents**: each with persona, voice sample, wants, secret, boundaries, memory hooks. Every named character is a future Encounter agent, so write them to be chatted with.
4. **World**: places, institutions, jargon (explain in-line for general NA readers), calendar of **upcoming events** (feeds World Events/map).
5. **Rules of the edge** (rebirth/foresight/etc.): what's knowable, what changes when he acts (butterfly effect), what is off-limits.
6. **State variables** for branching: relationships (-3..+3 per character), flags, resources (reputation/capital/time). Branches must be state differences, not dead ends (pattern adapted from story-skills' "state-differs-by-path" idea).
7. **Role modes**: reader / player / director. Flag `director_locked` when the twist depends on a fixed fate.
8. **Endings**: 3 (best, bittersweet, cost) for short stories; plus hidden chapter unlock conditions.
9. **Twist ledger**: 3-5 key reversals, each with setup chapter(s) and payoff chapter. Key twists need human gate **待批关键反转**.
10. **Content boundaries**: non-explicit; adult characters; no real-person likeness; real companies only in passing, fiction for any wrongdoing.

Voice rules: English for NA market is US English (see `na-localization`). Write once natively for the market, don't translate from Chinese.
Attribution: bible/character-management ideas adapted from danjdewhurst/story-skills (MIT) and 立项/大纲 methodology from LAY-lgtm/novel-writing-framework (MIT).
