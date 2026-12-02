# SwayPlay Story Engine
Claude Code / Cursor skills that turn trending tropes into SwayPlay-format playable chapters (Narrative · Decisions · Encounters · World Events · Cinematic markers) for the North American market. Local git only; not pushed anywhere.

## Pipeline
```
1 track      trend-to-trope-card   → trope-cards/*.md              (gate: 待批选题)
2 write      premise-and-bible     → stories/<id>/bible.md          (gate: 待批人设世界观)
             chapter-outline       → stories/<id>/outline.md        (gate: 待批关键反转)
             chapter-writer        → chapters/chNN.json + .md
3 polish     na-localization       → localized text + localization-notes.md
             proofread-qa          → qa-report.md  (PASS → 校对 → human → 上线)
```
Notion **Story Pipeline** database holds only cards + links (Status, Category, Human gate, Repo path). Long text stays here (Notion free-plan block limit).

## Use
Open the folder in Claude Code (skills auto-load from `.claude/skills/`) or Cursor and say e.g. "run trend-to-trope-card on <link>", "write chapter 2 of partner-track".
```
python3 -m venv .venv && .venv/bin/pip install jsonschema
.venv/bin/python scripts/validate.py stories/partner-track/chapters/ch01.json
.venv/bin/python scripts/qa_scan.py   stories/partner-track/chapters/ch01.json
.venv/bin/python scripts/render_chapter.py stories/partner-track/chapters/ch01.json > stories/partner-track/chapters/ch01.md
```
## Chinese version
Same steps 2-3; replace step 1 sources (番茄/起点/红果/DataEye) and swap `na-localization` for a `cn-localization` skill (todo).

## Layout
`schemas/chapter.schema.json` · `tropes/` · `trope-cards/` · `scripts/` · `stories/<id>/` · `NOTICE.md`
