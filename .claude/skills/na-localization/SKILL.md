---
name: na-localization
description: Rewrite a drafted chapter for North American (US) readers - names, settings, idioms, humor, workplace/money culture, sensitivity and banned tropes - without translating from Chinese. Use after chapter-writer and before proofread-qa, or on any imported CN-sourced draft.
---
# na-localization (Step 3a)

Goal: it should read as if written by an American genre author, for an American audience of commercial fiction / short-drama / romantasy readers. Keep every structural field of the JSON (ids, branches, schema) intact; change text only.

## Checklist
1. **Names**: US-plausible, period-correct, ethnically varied as the real setting would be (SF Bay: many Indian-American, Chinese-American, Latino, white founders/partners). No pinyin-in-English names unless the character is Chinese-American and it's intentional. Avoid "Alexander/Victoria/Sebastian" overload unless playing the trope.
2. **Setting & institutions**: use real US texture: Sand Hill Road, term sheets, cap tables, 409A, SAFEs, Series A, LP/GP, carry, Zoom/Slack/Notion, Caltrain, Blue Bottle, Manhattan/Midtown vs. Brooklyn, VC dinners, YC Demo Day. Explain jargon in one clause, in character, never with a lecture.
3. **Power & status cues**: Americans read status through equity, board seats, reputation, access, not family-clan hierarchy, "face", or seniority ritual. Replace "lose face" beats with reputation/credibility/deal-flow stakes.
4. **Idiom & register**: contractions, US spelling (color, realize), US units/dates (March 11, 2019; $ amounts; °F). Cut four-character-idiom rhythm and translated proverbs. Dialogue is brisker and more sarcastic than CN web-novel dialogue; humor = dry, self-deprecating, banter.
5. **Romance/interpersonal norms**: consent-forward, adult agency; no "domineering CEO forces" coercion played as romantic; boundaries respected on page (also protects agent personas).
6. **Money & legal realism**: no insider-trading-as-hero beats that read as endorsing crime; use "knowing what's coming" via legal edges (picking founders, market timing, term negotiation). Real companies/people only as passing context; wrongdoing always by fictional entities.
7. **Sensitivity**: no stereotyped Asian/Black/Latino/Indian side characters; avoid fatphobia/ableism/slur jokes; mental-health and suicide themes handled non-graphically (if burnout/death appears, no method). Celebrity category: fictional composite stars only.
8. **Banned / handle-with-care tropes for NA** (see `tropes/banned-and-risky.md`): forced marriage played straight, "slap for flirting" abuse romance, stalker-as-love, miscarriage-for-drama, real-person fanfic, minors in romantic framing (adult only; ages explicit if school-adjacent), explicit sexual content (out of scope: non-explicit only), ethnic-caricature villains.
9. **Hook rhythm**: US short-drama pacing favors a gut-punch every 1-2 minutes of read time; localize the *emotion* (betrayal, vindication) not the plot literals.

## Output
Localized JSON (overwrites text fields) + `localization-notes.md` per chapter listing changes with reasons and any decisions needed from a human (cultural judgment calls). Status → 本地化.
Attribution: localization/adaptation structure inspired by story-skills `adaptation` and `voice-style` (MIT). Original checklist content.
