#!/usr/bin/env python3
"""Render a chapter JSON into a readable Markdown file (narrative with decision points inline + appendices).
Usage: python scripts/render_chapter.py chapters/ch01.json > chapters/ch01.md"""
import json, sys
d = json.load(open(sys.argv[1]))
out = [f"# Chapter {d['chapter_number']}: {d['title']}", "",
       f"*{d['setting']['location']} — {d['setting']['time']} · POV: {d.get('pov','')} · ~{d['reading_time_minutes']} min · roles: {', '.join(d['roles']['supported'])}*", ""]
decs = {}
for x in d["decisions"]: decs.setdefault(x["scene_id"], []).append(x)
cines = {}
for c in d["cinematic_markers"]: cines.setdefault(c["scene_id"], []).append(c)
for s in d["narrative"]:
    out += [f"## {s['heading']}  `{s['scene_id']}`", "", s["text"].strip(), ""]
    for c in cines.get(s["scene_id"], []):
        out += [f"> 🎬 **Cinematic ({c['type']}, paid)** `{c['id']}` — {c['title']}", ""]
    for x in decs.get(s["scene_id"], []):
        out += [f"### ⚡ Decision `{x['id']}`{' (KEY)' if x.get('is_key_decision') else ''}: {x['prompt']}", ""]
        for o in x["options"]:
            out += [f"- **{o['id'].split('.')[-1].upper()}. {o['label']}** *(branch `{o['branch_id']}`, {o.get('tone','')}, rejoin {o.get('rejoin_at','-')})*",
                    f"  - Bridge: {o['bridge_text']}",
                    f"  - Consequence: {o['consequence']['immediate']}" + (f" Long-term: {o['consequence']['long_term']}" if o['consequence'].get('long_term') else "")]
        out.append("")
out += ["---", "## Encounters (character agents)", ""]
for e in d["encounters"]:
    p = e["persona"]
    out += [f"### {e['name']} (`{e['character_id']}`) — {e['role']}", f"- Modes: {', '.join(e['modes'])}; scenes: {', '.join(e['available_in_scenes'])}",
            f"- Summary: {p['summary']}", f"- Voice: {p['voice']}", f"- Wants: {p['wants']}", f"- Secret: {p['secret']}", f"- Boundaries: {p['boundaries']}", "- Memory hooks:"]
    out += [f"  - If *{m['trigger']}* → remembers: {m['remember']} → {m['effect']}" for m in e["memory_hooks"]]
    out.append("")
out += ["## World events", ""]
out += [f"- `{w['id']}` **{w['type']}** — {w['title']}: {w['body']} *(trigger: {w['trigger']})*" for w in d["world_events"]]
out += ["", "## Cinematic markers", ""]
out += [f"- `{c['id']}` **{c['type']}** @ {c['scene_id']} — {c['title']}: {c['shot_prompt']}" for c in d["cinematic_markers"]]
h = d["hook"]
out += ["", "## Hook", f"- **{h['type']}**: {h['cliffhanger']}", f"- Next-chapter promise: {h['next_chapter_promise']}"]
if d.get("payoff"): out += ["", f"## Payoff (shuang beat)", f"- {d['payoff']['type']}: {d['payoff']['description']}"]
print("\n".join(out))
