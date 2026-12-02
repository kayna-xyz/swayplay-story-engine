---
name: chapter-outline
description: Produce the full-story outline and per-chapter beat sheets in SwayPlay schema (decision placement, encounters, world events, cinematic slots, hook, payoff, paywall). Use after the bible is approved, before drafting chapters.
---
# chapter-outline (Step 2b)

Input: approved `bible.md`. Output: `stories/<id>/outline.md` (+ optional `outline.json`).

## For every chapter specify
- Title, location/time, POV, target reading time (short story chapters: 2-4 min each; whole story 10-30 min).
- **Beats** (3-5 scenes). Open in motion; no weather/waking-up preambles unless they hide a hook.
- **3-5 Decisions**: placed at pressure points; each option has an immediate consequence, a state change, and a branch id; branches rejoin within 1-2 scenes (bottleneck structure) so the cost of writing stays bounded. One decision per chapter may be a **key decision** that changes later chapters.
- **Encounters**: who can be spoken to, in which scenes, via chat/call/groupchat.
- **World Events**: at least one per chapter (card, invitation, news ticker, message, map update, upcoming event).
- **Cinematic slots** (paid): only at first meeting, confession, twist, discovery, big decision, ending. Max 2 per chapter.
- **Hook** at chapter end (reveal / threat / reversal / question / temptation / countdown) and its next-chapter promise.
- **Payoff cadence**: a small win (打脸/reversal/status upgrade/clever deduction) every 3-5 chapters; one in ch1 is strongly preferred.
- **Paywall**: for short stories mark chapter 1-2 free; the paywall chapter ends one beat before the twist. For serialized/long-form use the NA norm (free ≈ ep 1-10, first paid ≈ ep 11) from `tropes/README.md`.

## Checks before handing off
- Arc has a midpoint reversal and a cost at the end (power fantasy without cost reads cheap).
- No unreachable branch; every decision option has a `branch_id` and `rejoin_at`.
- Gate: ask for **待批关键反转** if the outline changes a twist.
Attribution: choice-graph/bottleneck planning adapted from story-skills `interactive-fiction` (MIT); chapter rhythm tables adapted from oh-story-claudecode `story-short-write`/`story-long-write` (MIT).
