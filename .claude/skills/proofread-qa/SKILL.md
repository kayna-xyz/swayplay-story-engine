---
name: proofread-qa
description: Final QA on a localized chapter - de-AI-flavor, continuity/consistency, hook strength, decision quality, paywall placement, schema validation, content safety - and produce a pass/fail report. Use after na-localization; gate before "上线".
---
# proofread-qa (Step 3b)

Run in this order and write `qa-report.md` next to the chapter.

1. **Mechanical**: `.venv/bin/python scripts/validate.py <ch.json>` and `.venv/bin/python scripts/qa_scan.py <ch.json>`. Hits from qa_scan are leads, not verdicts.
2. **De-AI flavor** (three layers, adapted from oh-story-claudecode `story-deslop`, MIT): *expression* (stock phrases: "a testament to", "couldn't help but", "heart pounded", "let out a breath", over-use of em dashes, triplet lists, "not X but Y" tics), *narration* (every sentence the same length/shape, emotions named instead of enacted, generic sensory filler), *story logic* (events without cause, characters who explain their own feelings). Fix by rewriting, not by adding micro-gestures.
3. **Consistency**: names, dates, money amounts, titles, who-knows-what against the bible and earlier chapters' state_changes. Rebirth foresight must obey the bible's rules.
4. **Hook check**: first 3 sentences give a reason to continue; final line leaves an open question; `hook.next_chapter_promise` is actually delivered in the outline.
5. **Decision quality**: 3-5 decisions; options are genuinely different in tone and cost; each has consequence + state change + rejoin; no strawman option; at least one key decision per chapter-or-two.
6. **Payoff & paywall**: small payoff cadence respected (ch1 should have one); paywall chapter cuts one beat before the twist; cinematic markers only on the six allowed moment types.
7. **Agents**: each encounter persona has boundaries; secret not leaked by default; memory hooks are testable.
8. **Safety**: non-explicit, adults only, no real-person likeness or defamatory claims, no instructional harm.
9. **Verdict**: PASS / PASS-WITH-NOTES / FAIL with a numbered fix list. Only PASS moves status to 校对 → ready for human review; "上线" requires Ky.
Attribution: review/deslop methodology adapted from oh-story-claudecode (MIT) and story-skills `editorial-review`/`revision-continuity` (MIT).
