---
name: trend-to-trope-card
description: Turn a trending title/chart entry/BookTok topic into a reusable "trope card" (hook formula, beats, payoff cadence, risks) for SwayPlay. Use when the user pastes a chart, link or title and asks "what's working", "make a trope card", or when starting step 1 of the pipeline (track hits).
---
# trend-to-trope-card (Step 1: track → card)

Input: a trend source (chart row, ReelShort/DramaBox/Webnovel/Wattpad/BookTok item, X post, or the weekly n8n dump in `inbox/`).
Output: `trope-cards/<category>--<slug>.md` using the template below, plus a one-line row proposal for the Notion **Story Pipeline** (Status=选题, Human gate=待批选题).

## Procedure
1. Identify category from `tropes/README.md` (男频重生创业爽文, 女频言情, 重生, 黑手党, 逆袭反转, 悬疑探案, 动漫, 名人, 18+, 狼人/奇幻). If none fits, propose a new one; don't force it.
2. Extract the **hook formula** (who + wound + impossible advantage + clock). Strip names and plot; keep the engine.
3. Extract beats: episode-1 hook, first reversal, first "shuang" payoff, paywall cliff (NA norm: free ≈ ep 1-10, first paid ≈ ep 11, cliff stops one beat before a twist), small payoff every 3-5 episodes.
4. Map to SwayPlay mechanics: which beats become Decisions (3-5/chapter), who becomes an Encounter agent, which scenes get paid Cinematics (first meeting, confession, twist, discovery, big decision, ending), what World Events (cards/invitations/news) fit.
5. Record evidence level: `verified` (primary source opened), `third-party` (chart site), `unverified`. Never present third-party numbers as fact.
6. Safety: 18+ category stays at theme level, no explicit content; characters are adults; no real people's likeness/claims (celebrity category = fictional composite celebrities only).
7. Do not copy text from the source; ideas and structure only.

## Template
```
# <trope name>  (category: …, audience: 男频/女频, market: NA)
Evidence: verified|third-party|unverified — source URLs
Hook formula: …
Reader fantasy (one sentence): …
Beat map: ep1 hook / ep3 first reversal / ep5 small payoff / ep10 cliff / ep11 paywall / …
Decision patterns: … | Encounter cast archetypes: … | World-event ideas: … | Cinematic moments: …
NA localization notes: … | Saturation risk: … | Pairs well with: …
```
Attribution: structure inspired by trend-analysis ideas in zenstory-ai/oh-story-claudecode (MIT).
