import json
S1 = """The first thing Ethan Cole noticed was the smell: burnt coffee and dry-erase marker. The second was that he wasn't dead.

"...which is why I'd like Ethan to walk us through how a done deal became a wire we never sent."

Victor Lang had a voice built for rooms like this one. Low, even, almost kind. Seven faces turned toward Ethan around a long walnut table on the second floor of Meridian Ridge Capital, Sand Hill Road, Menlo Park. Behind Victor, the whiteboard read MON 3/11/19. Somebody had drawn a sad little rocket under it.

Ethan's hands were smooth. No tremor, no reading glasses, none of the antacids and cold coffee that had carried him to a parking garage in 2026, a laid-off badge still clipped to his belt and the concrete rising to meet him. He pressed a thumbnail into his palm. It hurt. Good.

He knew this meeting. He had lived it once, and spent seven years replaying it. Victor would call the Brightline pass a failure of nerve. Three partners would nod. By Friday, Ethan would be carrying a cardboard box to the parking lot.

"Ethan?" Victor said. "We're all waiting."

On the screen over Victor's shoulder, one slide glowed: HALCYON PAY. Q4 ARR $41.2M, +212% YoY. The crown jewel of the portfolio, and the reason Victor's name was on a Series C term sheet.

Ethan remembered that number. He also remembered a June 2020 headline, an SEC letter, and what the number had really been worth: about twenty-six million, once you stopped counting the same contracts twice."""
S2 = """The meeting ended the way Ethan remembered, with a smile and a deadline.

"Friday," Victor said, gathering his tablet. "Bring me a deal I can believe in, Ethan. Or bring a box."

Elena Cho caught up with him by the kitchen, holding two coffees and wearing the expression of someone who'd been handed a live grenade. She was a senior associate, sharp and underpaid. In his old life, she'd left the firm eight months from now without saying goodbye.

"Where did that come from?" she asked, low. "Nobody asks that question. I've been on that deal since October, and the answer's buried on page nine of the data room. I almost missed it."

She handed him a coffee. Her hand wasn't quite steady.

"You can tell me," she said. "Or you can tell me nothing and I'll find out anyway. Which is it?\""""
S3 = """Conference Room B had a view of a parking lot and a single, stubborn oak. Priya Nair stood in front of it with a laptop, a duffel bag of hardware, and the specific calm of a founder who'd been told no forty times.

"Voltline reads battery health from the charging signal," she said. "No sensors, no teardown. Fleets know which vans are about to die before the vans do."

Ethan listened to the whole thing and felt something tighten in his chest. In 2024, an automaker would pay four billion dollars for this company. Today it was two people and a garage in Fremont, and the senior partner in the room had checked his watch three times in nine minutes.

"I have a call," Victor said, and left. The door clicked behind him. It sounded like an answer.

Priya didn't flinch. She closed the laptop halfway. "So that's a pass."

"It's a courtesy meeting," Ethan said. "That's what it's called when we already said no."

"And you're still here." She tilted her head. "Do you always stay after your partner leaves?"

Ethan looked at the duffel bag, the oak, the clock over the door. Four days. One chance to make somebody believe him."""
S4 = """By 8:47 that night, Ethan was in a Redwood City apartment he hadn't seen in seven years, eating cereal over the sink and trying to remember where he'd left the person he used to be.

His phone buzzed twice on the counter.

The first was a press alert: MERIDIAN RIDGE CAPITAL LEADS $60M SERIES C IN HALCYON PAY. Closing Friday, 4:00 p.m. Same day as his deadline. Same hour, if Victor had his way.

The second was an email from a Gmail address Ethan didn't recognize. Subject line: *Page nine.*

He opened it.

*I've been waiting eight months for someone in that room to say it out loud. Caltrain lot, 6 a.m. Don't tell Victor, don't forward this, and don't ask me anything over text. One thing before you sleep: find out who signed Halcyon's audit letter. It wasn't who Victor says it was. — E.*

Ethan read it three times. Somewhere in the dark outside, a train horn sounded, long and low, the way it had on a night he'd forgotten and now remembered perfectly.

In his old life, Elena Cho never sent this email.

Which meant that by 4:00 p.m. Friday, something was already different."""
def opt(id_, label, tone, br, rejoin, bridge, imm, lt, sc, ct=None):
    c = {"immediate": imm, "long_term": lt, "state_changes": sc}
    if ct: c["cinematic_trigger"] = ct
    return {"id": id_, "label": label, "tone": tone, "branch_id": br, "rejoin_at": rejoin, "bridge_text": bridge, "consequence": c}
BR = {
 "a": """Ethan stood, walked to the screen, and set a finger on the line. "Q4 ARR is $41.2 million. Page nine of the data room shows $26 million contracted. The rest is pilot contracts counted again as renewals." The room went very quiet. Victor's smile didn't move, but a muscle near his eye did.""",
 "b": """"I made the Brightline call and I own it," Ethan said. "Give me until Friday to bring you something better." Victor nodded, pleased to be generous. Ethan watched the Halcyon number glow over his shoulder the whole time he spoke, and hated how easy the silence was.""",
 "c": """"Quick question on the Halcyon slide," Ethan said. "Does the $41.2 million include the pilots that converted in November, or only the ones that renewed?" Elena Cho, two seats down, stopped typing. Victor started to answer, and then, slowly, didn't."""}
d = {
 "story_id": "partner-track", "chapter_id": "ch01", "chapter_number": 1, "title": "Page Nine", "language": "en-US",
 "pov": "Ethan Cole, close third, past tense",
 "setting": {"location": "Meridian Ridge Capital, Menlo Park, CA (then Redwood City)", "time": "Monday, March 11, 2019"},
 "reading_time_minutes": 5,
 "roles": {"supported": ["reader", "player", "director"], "director_locked": False},
 "narrative": [
  {"scene_id": "s1", "heading": "9:02 AM: The Partner Meeting", "text": S1},
  {"scene_id": "s2", "heading": "9:41 AM: The Kitchen", "text": S2},
  {"scene_id": "s3", "heading": "11:00 AM: Conference Room B", "text": S3},
  {"scene_id": "s4", "heading": "8:47 PM: Redwood City", "text": S4}],
 "decisions": [
  {"id": "ch01.d1", "scene_id": "s1", "prompt": "Victor is waiting. Halcyon's number is wrong, and you're the only one who knows why. What do you do?", "options": [
    opt("ch01.d1.a", "Correct Victor's slide, in front of everyone", "bold", "ch01.b1a", "s2", BR["a"],
        "Public win. The partners see a junior who reads data rooms; Victor now sees a threat.", "Victor treats you as an opponent from day one and may pre-empt you.",
        {"relationships": {"victor_lang": -2, "elena_cho": 1}, "flags": ["public_correction"], "resources": {"reputation": 2}}),
    opt("ch01.d1.b", "Take the blame and ask for until Friday", "cautious", "ch01.b1b", "s2", BR["b"],
        "Safe. Nobody is alarmed, and nobody believes in you either.", "Victor underestimates you, which buys room but costs credibility.",
        {"relationships": {"victor_lang": 0, "elena_cho": -1}, "flags": ["stayed_quiet"], "resources": {"reputation": -1}}),
    opt("ch01.d1.c", "Ask a question and let the room find the error", "clever", "ch01.b1c", "s2", BR["c"],
        "Victor can't answer cleanly. The room notices, and you never said he was wrong.", "Elena and at least one senior partner start watching Halcyon.",
        {"relationships": {"victor_lang": -1, "elena_cho": 2, "marguerite_ostrow": 1}, "flags": ["seeded_doubt"], "resources": {"reputation": 1}})]},
  {"id": "ch01.d2", "scene_id": "s2", "prompt": "Elena wants to know how you saw it. What do you give her?", "options": [
    opt("ch01.d2.a", "A half-truth: 'I ran the numbers on the train.'", "cautious", "ch01.b2a", "s3",
        "\"On the train,\" Ethan said. \"I was bored.\" Elena gave him a look that said she'd file that away for later.",
        "She accepts it for now, but notes the lie.", "If she catches the lie later, trust drops hard.",
        {"relationships": {"elena_cho": 0}, "flags": ["lied_to_elena"]}),
    opt("ch01.d2.b", "Ask for her Halcyon files: 'Show me everything you have.'", "reckless", "ch01.b2b", "s3",
        "\"Show me everything you have on Halcyon,\" Ethan said. Elena glanced at the glass walls of the kitchen. \"Not here,\" she whispered, and then, not unkindly: \"You're either very brave or very stupid.\"",
        "She's alarmed but intrigued, and moves the conversation off-site.", "Unlocks her private file early. Raises the risk Victor hears about it.",
        {"relationships": {"elena_cho": 1}, "flags": ["asked_for_files"], "resources": {"time": 1}}),
    opt("ch01.d2.c", "Change the subject: 'Buy me a real coffee and I'll tell you.'", "warm", "ch01.b2c", "s3",
        "\"Buy me a real coffee,\" Ethan said, \"and I'll tell you what I can.\" Elena's mouth twitched, almost a smile. \"You owe me an explanation, not a flirtation.\" She walked away, but she was still smiling.",
        "Lightens the mood and builds rapport without lying.", "She's more willing to meet one-on-one.",
        {"relationships": {"elena_cho": 2}, "flags": ["coffee_promise"]})]},
  {"id": "ch01.d3", "scene_id": "s3", "is_key_decision": True, "prompt": "Priya is waiting for your answer. Victor has already passed. What do you tell her?", "options": [
    opt("ch01.d3.a", "'Give me 72 hours. I'll fight for this.'", "bold", "ch01.b3a", "s4",
        "\"Give me seventy-two hours,\" Ethan said. \"I can't promise Meridian. I can promise I'll fight.\" Priya studied him for a long second. \"Seventy-two,\" she said. \"Then I start returning other calls.\"",
        "Priya commits to 72 hours. You've gone around Victor.", "Opens the Voltline lead-investor path. Victor may find out you promised something he vetoed.",
        {"relationships": {"priya_nair": 3, "victor_lang": -2}, "flags": ["promised_priya"], "resources": {"time": -1}}, "ch01.c1"),
    opt("ch01.d3.b", "'Send me your last 24 months of fleet data first.'", "clever", "ch01.b3b", "s4",
        "\"Send me your last twenty-four months of fleet data,\" Ethan said. \"If it says what you say it says, we'll talk.\" Priya blinked. \"No one's asked for that before.\" She almost smiled.",
        "Priya sees you as a serious investor. You've committed to nothing.", "You'll need real numbers to move Marguerite or the partnership.",
        {"relationships": {"priya_nair": 2, "victor_lang": 0}, "flags": ["asked_for_data"]}, "ch01.c1"),
    opt("ch01.d3.c", "'Honestly? Come back in six months.'", "cold", "ch01.b3c", "s4",
        "\"Come back in six months,\" Ethan said, and heard how hollow it sounded. Priya nodded once, picked up her duffel, and walked out. The oak outside shook in the wind.",
        "Safe, and it costs you the company you remember.", "Voltline may close with another fund. Reversing later costs more.",
        {"relationships": {"priya_nair": -2}, "flags": ["turned_priya_away"]}, "ch01.c1")]},
  {"id": "ch01.d4", "scene_id": "s4", "prompt": "It's 8:47 p.m. A Series C closes Friday at 4 p.m. and Elena has just handed you a thread. What do you do tonight?", "options": [
    opt("ch01.d4.a", "Open a private file and reconcile Halcyon line by line", "clever", "ch01.b4a", "end",
        "He pulled a legal pad from a box he'd forgotten he owned and wrote HALCYON across the top. By midnight he had four columns, and the second column didn't match the third.",
        "You start the evidence trail: three mismatches by midnight.", "Gives you proof to use in ch2-3 instead of just suspicion.",
        {"relationships": {"elena_cho": 1}, "flags": ["halcyon_file"], "resources": {"time": -1}}),
    opt("ch01.d4.b", "Call Marguerite Ostrow, the retired founding partner", "cautious", "ch01.b4b", "end",
        "Marguerite Ostrow answered on the fourth ring. \"Ethan Cole,\" she said, in a voice like a closing door. \"It's nine p.m. This had better be about money or the dead.\"",
        "Marguerite takes the call and tests you. She'll listen, but only once.", "She can be your senior ally, or the person who tells Victor.",
        {"relationships": {"marguerite_ostrow": 2, "victor_lang": 0}, "flags": ["called_marguerite"], "resources": {"time": -1}}),
    opt("ch01.d4.c", "Leave Halcyon for tonight; work Voltline's numbers", "cold", "ch01.b4c", "end",
        "Halcyon could wait one night. Voltline couldn't. Ethan opened a spreadsheet and typed Priya's company name into the first cell as if it were a promise.",
        "Strong Voltline model by morning, and no new Halcyon evidence.", "Elena may read this as you ignoring her warning.",
        {"relationships": {"elena_cho": -1, "priya_nair": 1}, "flags": ["voltline_model"], "resources": {"time": -1}})]}],
 "encounters": [
  {"character_id": "victor_lang", "name": "Victor Lang", "role": "Managing Partner, antagonist", "available_in_scenes": ["s1", "s3"], "modes": ["chat", "call"],
   "persona": {"summary": "52, polished, patient, never raises his voice. Built the firm's brand on Halcyon.", "voice": "Low, warm, quietly cutting. Uses first names and 'my friend' before a knife.",
               "wants": "Close the Series C Friday and keep his narrative intact.", "secret": "He knows the Halcyon ARR is inflated and has been told by someone he trusts.", "boundaries": "Never admits fault; never threatens openly; deflects to process."},
   "memory_hooks": [{"trigger": "player corrected the Halcyon slide publicly", "remember": "Ethan embarrassed him in front of partners", "effect": "Cooler tone, assigns Ethan fewer deals, watches his data room logins"},
                    {"trigger": "player promised Priya 72 hours", "remember": "Ethan went around him on Voltline", "effect": "Offers Ethan a 'safe' deal to distract him"}],
   "ripple_effects": ["If player asks about the audit letter, Victor changes the subject within one line.", "If player flatters him, he grants a small favor and records it."]},
  {"character_id": "elena_cho", "name": "Elena Cho", "role": "Senior Associate, wary ally", "available_in_scenes": ["s2", "s4"], "modes": ["chat", "call"],
   "persona": {"summary": "30, analytical, underpaid, exhausted. Suspects the Halcyon numbers, afraid of the cost of saying so.", "voice": "Quick, dry, short sentences. Humor when stressed. Never over text.",
               "wants": "Someone senior enough to believe her, and an exit from the firm with her name clean.", "secret": "She's the anonymous sender of the 'Page nine' email.", "boundaries": "Won't discuss evidence over text; won't commit to going on record until she trusts him."},
   "memory_hooks": [{"trigger": "player lied about 'the train'", "remember": "Ethan lied to her once", "effect": "Tests him with a trick question at the Caltrain meeting"},
                    {"trigger": "player kept the coffee promise", "remember": "he showed up", "effect": "Shares one extra document unprompted"}],
   "ripple_effects": ["If player pushes for files over chat, she goes silent for a day.", "If player mentions the audit letter first, she realizes he knows more than he should."]},
  {"character_id": "priya_nair", "name": "Priya Nair", "role": "Founder, Voltline", "available_in_scenes": ["s3", "s4"], "modes": ["chat", "call"],
   "persona": {"summary": "33, ex-battery-systems engineer, founder of Voltline. Forty rejections deep, still polite.", "voice": "Precise, a little funny, allergic to hype. Ends pitches with a question.",
               "wants": "A lead investor who understands the technical edge and will fight for the round.", "secret": "She has a second term sheet offer she hasn't mentioned, from a fund she doesn't like.", "boundaries": "Won't share the sensitive customer list before a signed NDA."},
   "memory_hooks": [{"trigger": "player promised 72 hours", "remember": "the deadline and what he said", "effect": "Calls at hour 71 for an answer"},
                    {"trigger": "player asked for 24 months of data", "remember": "he asked for the right thing", "effect": "Sends data with an annotated note"}],
   "ripple_effects": ["If player ghosts her, she signs the other term sheet.", "If player is honest about Victor, her trust jumps and she asks who the real partner is."]},
  {"character_id": "marguerite_ostrow", "name": "Marguerite Ostrow", "role": "Retired founding partner, kingmaker", "available_in_scenes": ["s4"], "modes": ["call"],
   "persona": {"summary": "71, co-founded Meridian Ridge in 1994; retired to Atherton but still holds a board seat on the management company.", "voice": "Slow, dry, aphoristic. Tests with questions, never gives answers first.",
               "wants": "The firm's reputation intact; someone with taste to replace Victor eventually.", "secret": "She had her own doubts about the Halcyon audit and never acted on them.", "boundaries": "Will not take sides without evidence; won't be recorded."},
   "memory_hooks": [{"trigger": "player seeded doubt in the partner meeting", "remember": "he asked the right question", "effect": "Takes his call on the first ring"},
                    {"trigger": "player calls without evidence", "remember": "he came unprepared", "effect": "Ends the call in two minutes and waits"}],
   "ripple_effects": ["If player lies to her once, she'll know within a day."]}],
 "world_events": [
  {"id": "ch01.w1", "type": "invitation", "title": "Courtesy Meeting: Voltline", "body": "Calendar hold, Mon 11:00 AM, Conference Room B. 'Founder: Priya Nair. Courtesy only. V.L.'", "trigger": "start of scene s3", "when": "Mon 11:00 AM"},
  {"id": "ch01.w2", "type": "news", "title": "Meridian Ridge leads $60M Series C in Halcyon Pay", "body": "Press alert: closing Friday, 4:00 p.m. PT. Halcyon reports $41.2M ARR, up 212% year over year.", "trigger": "start of scene s4"},
  {"id": "ch01.w3", "type": "upcoming_event", "title": "Friday 4:00 p.m.: Series C closes. Your deadline.", "body": "Victor's deadline for a 'deal he can believe in' lands in the same hour as the wire cutoff.", "trigger": "end of scene s1", "when": "Fri 3/15/2019 4:00 PM PT"},
  {"id": "ch01.w4", "type": "message", "title": "Subject: Page nine", "body": "Anonymous email: 'Caltrain lot, 6 a.m. Find out who signed the audit letter.'", "trigger": "scene s4, after decision ch01.d4"}],
 "cinematic_markers": [
  {"id": "ch01.c1", "type": "first_meeting", "scene_id": "s3", "title": "Priya & the oak", "shot_prompt": "Vertical 20s: a nearly empty conference room, a founder with a laptop and a duffel bag facing a man who looks at her like he's seeing a ghost; a partner exits, a door clicks shut; close on the young man's hand pressing his palm. Natural light, grounded, non-explicit.", "paid": True, "highlight_card_title": "The pitch no one wanted"},
  {"id": "ch01.c2", "type": "discovery", "scene_id": "s1", "title": "The number on the slide", "shot_prompt": "Vertical 15s: a man in a gray blazer wakes at a boardroom table; slow push-in on a glowing slide reading $41.2M ARR; flashback glimpse of a parking garage floor; he looks up as every head turns.", "paid": True, "highlight_card_title": "Reborn at the partner meeting"}],
 "hook": {"type": "reveal", "cliffhanger": "An anonymous email says Halcyon's audit letter wasn't signed by who Victor says. In his old life, Elena never sent this email. Something already changed.", "next_chapter_promise": "Ch2: 6 a.m. at the Caltrain lot: who signed the audit letter, and why Elena is scared."},
 "payoff": {"type": "reversal / competence", "description": "Ethan exposes or probes Halcyon's inflated ARR in front of the partners, and the room goes silent."},
 "paywall": {"free": True, "first_paid": False, "note": "Free chapter. Paywall placement pending AB test (see outline). Cinematics are paid add-ons."}}
json.dump(d, open("stories/partner-track/chapters/ch01.json", "w"), indent=2, ensure_ascii=False)
