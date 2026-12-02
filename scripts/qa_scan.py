#!/usr/bin/env python3
"""Deterministic proofread pre-checks on a chapter JSON: AI-flavor phrases, hook presence, decision counts, word count.
Hits are leads, not verdicts - the proofread-qa skill still does the judgement pass.
Usage: python scripts/qa_scan.py stories/<id>/chapters/ch01.json"""
import json, re, sys
BANNED = ["tapestry", "testament to", "a symphony of", "little did", "couldn't help but", "shivers down", "let out a breath", "a breath he didn't know",
          "heart pounded in his chest", "in that moment", "delve", "unbeknownst", "orbs", "ministrations", "barely above a whisper", "the weight of", "palpable",
          "electric", "sent a shiver", "eyes widened", "mind raced", "time seemed to slow", "it was as if", "a mix of", "whirlwind of emotions"]
# Chinese-English / non-US markers
NON_US = ["colour", "favour", "realise", "organis", "centre", "mum ", "lorry", "flat ", "queue", "whilst", "boss lady", "young master", "face-slap", "dantian", "cultivat"]
d = json.load(open(sys.argv[1]))
text = " ".join(s["text"] for s in d["narrative"])
low = text.lower()
words = len(text.split())
print(f"words(narrative): {words}  scenes: {len(d['narrative'])}  decisions: {len(d['decisions'])}  encounters: {len(d['encounters'])}  cinematics: {len(d['cinematic_markers'])}")
hits = [b for b in BANNED if b in low]
print("AI-flavor hits:", hits or "none")
print("non-US markers:", [b for b in NON_US if b in low] or "none")
print("em-dash count:", text.count("—"), "(target <= 1 per 150 words ->", "OK" if text.count("—") <= words / 150 else "HIGH", ")")
sents = [len(s.split()) for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
print(f"sentence length mean {sum(sents)/len(sents):.1f}, max {max(sents)}; short(<=6) share {sum(1 for x in sents if x<=6)/len(sents):.0%}")
print("hook:", d["hook"]["type"], "|", d["hook"]["cliffhanger"][:90])
last = d["narrative"][-1]["text"].strip().splitlines()[-1]
print("last line of chapter:", last)
print("decision count 3-5:", 3 <= len(d["decisions"]) <= 5, "| key decision present:", any(x.get("is_key_decision") for x in d["decisions"]))
print("paid cinematics present:", any(c["paid"] for c in d["cinematic_markers"]), "| payoff in chapter:", bool(d.get("payoff")))
