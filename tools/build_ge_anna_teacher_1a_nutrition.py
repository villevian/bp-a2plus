"""Teacher script for Anna · 1A+ Nutrition & allergies. Usage: python3 build_ge_anna_teacher_1a_nutrition.py /path/to/ge-anna"""
import sys, os
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ge-anna"
HEAD = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "teacher_head_anna_1a2.html")).read()

def blk(tm, title, outcome, sees, script, only=False):
    s = "".join(script)
    if sees:
        bb = '<div class="bb"><div class="task"><div class="lab">What Anna sees</div>%s</div><div><div class="lab">Your script</div>%s</div></div>' % (sees, s)
    else:
        bb = '<div class="bb"><div><div class="lab">Your script</div>%s</div></div>' % s
    return '<div class="b%s"><div class="bh"><span class="tm">%s</span><h2>%s</h2></div><div class="bo"><b>Outcome:</b> %s</div>%s</div>' % (" only" if only else "", tm, title, outcome, bb)
T = lambda x: '<p class="t"><b>You:</b> %s</p>' % x
A = lambda x: '<p class="a"><b>Anna:</b> %s</p>' % x
N = lambda x: '<p class="n">%s</p>' % x
FX = lambda x: '<p class="fix">✏️ %s</p>' % x

PLAN = [("0–3", "Start · what we do today and why"), ("3–8", "1B · Homework check: chunks"), ("8–11", "1C · Her patterns from 7 Dec"), ("11–16", "1D · Her two places (speaking)"),
        ("16–19", "2A · Compound nouns: rules"), ("19–24", "2B–2C · Practice"), ("24–26", "2D · Coach talk"), ("26–34", "3 · Reading: food labels"),
        ("34–37", "3D · Coach talk: high in / rich in"), ("37–41", "4A–4B · Allergy vs intolerance"), ("41–47", "4C–4D · At the café + role-play"),
        ("47–57", "5 · Final speaking: recommend a place"), ("57–60", "Wrap-up · homework")]
B = []
B.append(blk("0–3 min", "Start · what we do today and why", "Anna knows the goal and why it matters for her as a nutrition coach.", "", [
    T("Hi Anya! How was your week? Did you eat out anywhere?"), A("(short answer – note one or two mistakes)"),
    T("Last time we did restaurant chunks. Today we check them, and then we learn to talk <b>like a coach</b>: compound nouns like <i>food label, blood sugar</i>, nutrition words like <i>high in fibre, added sugar</i>, and the difference between an <b>allergy</b> and an <b>intolerance</b>."),
    T("At the end you recommend a café or restaurant to a client who is lactose intolerant – in English, with 5–6 chunks. OK?"),
    N("This lesson is our own follow-up to Roadmap 1A (what we planned on 7 Dec: compound nouns, nutrition, allergies). Exercises 4–11 of 1A in the book (listening, noun phrases) are still not done – the noun phrases come back in step 5A as a prompt, and you can do the book pages next time.")], only=True))
B.append(blk("3–8 min", "1B · Homework check: chunks", "Anna recalls 10 chunks from the homework without looking.",
    "<b>1B</b> Ten sentences, one missing word each: top · packed · ages · wrong · plenty · value · up · in · fancy · to.", [
    T("Close the homework. I read the sentence, you say it with the full chunk – then type the word."),
    N("Fast pace. After each one she repeats the chunk as one long word: <i>plentyofchoice, bookinadvance</i>."),
    N("Answers: 1 top · 2 packed · 3 ages · 4 wrong · 5 plenty · 6 value · 7 up · 8 in · 9 fancy · 10 to"),
    FX("Watch for <b>plenty of choice</b> (she said <i>plenty choice</i>) and <b>allergic to</b> (not <i>on/for</i>).")]))
B.append(blk("8–11 min", "1C · Her patterns from 7 Dec", "Anna chooses the natural form in six of her own typical errors.",
    "<b>1C</b> Choose: don’t often eat out · once a week · the healthiest · plenty of choice · Does that suit you? · hard to continue.", [
    T("These are your sentences from last time. Which one sounds natural? Why?"),
    N("Ask for the reason each time: habit → present simple · short adjective → -iest · it is + adjective + to. The page gives the rule if she is wrong."),
    T("Now say it about you: <i>How often do you eat out?</i>"), A("I don’t often eat out – maybe once a week.")]))
B.append(blk("11–16 min", "1D · Her two places (speaking)", "Anna tells two stories from the homework with at least three chunks each.",
    "<b>1D</b> Tell about your good place and your bad place (1 min each) + chunk box.", [
    T("In the homework you wrote about two places – a good one and a bad one. Tell me about them. Don’t read!"),
    N("Count the chunks you hear. Ask one follow-up for each place: <i>Was it good value? Would you take a client there?</i>"),
    N("If she didn’t do 4B/4C: give her 1 minute to plan one place with the chunk box, then she speaks."),
    FX("Past forms in stories: <b>we waited ages · they got our order wrong · they’d put up the prices</b>.")]))
B.append(blk("16–19 min", "2A · Compound nouns: rules", "Anna knows five rules: what kind, singular first noun, stress, container vs content, spelling.",
    "<b>2A</b> Rule box: food diary · vegetable soup · two-week plan · FOOD label · coffee cup vs cup of coffee.", [
    T("Last time you said <i>fish place</i> and <i>sushi place</i>. That’s a compound noun: the first noun says <b>what kind</b>. What other ones do you use with clients?"),
    A("food diary, meal plan, protein bar…"),
    T("Rule 2: the first noun is like an adjective, so no <b>-s</b>: a vegetable soup, a two-week plan. Rule 3: stress the first noun – say <b>FOOD</b> diary, <b>JUNK</b> food."),
    T("Rule 4 – quick question: a <i>coffee cup</i> or a <i>cup of coffee</i> – which one can you drink?"), A("A cup of coffee.")]))
B.append(blk("19–24 min", "2B–2C · Practice", "Anna uses 16 compound nouns correctly.",
    "<b>2B</b> Choose the form (8). <b>2C</b> Complete with the second noun: food · size · cravings · products · list · label · sugar · prep.", [
    N("2B answers: 1 vegetable soup · 2 two-week meal plan · 3 a cup of tea · 4 salad bowl · 5 food label · 6 blood sugar · 7 a plate of pasta · 8 food diary"),
    N("2C answers: 1 food · 2 size · 3 cravings · 4 products · 5 list · 6 label · 7 sugar · 8 prep"),
    T("Read 2C aloud – stress on the first noun."), FX("<b>dairy</b> /ˈdeəri/ (not <i>daily</i>) · <b>portion</b> /ˈpɔːʃn/.")]))
B.append(blk("24–26 min", "2D · Coach talk", "Anna uses three compound nouns in sentences about her clients.", "<b>2D</b> Three compound nouns – how do you use them with clients?", [
    T("Choose three and tell me how you use them with your clients."), A("I ask my clients to keep a food diary for two weeks, because …"),
    N("Push for a reason with <i>because / so that</i>.")]))
B.append(blk("26–34 min", "3 · Reading: food labels", "Anna reads a coach’s blog post for gist and detail and learns eight nutrition words.",
    "<b>3A</b> Main idea (a–c). <b>3B</b> True / false (6). <b>3C</b> Match 8 words: fibre · saturated fat · added sugar · whole grain · processed · nutrients · high in / rich in · a serving.", [
    T("This is a blog by a nutrition coach – like you. Read it in two minutes: what’s the main idea?"), A("b – the label tells you quickly if a product is a good choice."),
    T("Now true or false. Then match the words."), N("3A b · 3B T F F T F T · 3C fibre = the part of plants… · serving = one portion the producer suggests. The letters are on the page; it checks itself."),
    T("Do you agree with the coach? What would you add?"), N("Her expert topic – let her talk 1–2 minutes. Note her words, then give her the English chunk.")]))
B.append(blk("34–37 min", "3D · Coach talk: high in / rich in", "Anna describes three foods with high in / low in / rich in / full of.", "<b>3D</b> Three foods you recommend or don’t recommend.", [
    T("Tell me about three foods: one you always recommend, one you never recommend, one that is “it depends”."), A("Herring is rich in omega-3…"),
    FX("<b>high in</b> sugar (not <i>high of</i>) · <b>full of</b> calories (her chunk from 7 Dec) · <b>processed</b> /ˈprəʊsest/.")]))
B.append(blk("37–41 min", "4A–4B · Allergy vs intolerance", "Anna explains the difference and sorts six cases.", "<b>4A</b> Table + chunks + coeliac disease. <b>4B</b> Allergy or intolerance (6).", [
    T("Nina from the last lesson said: <i>I can’t eat bread and things like that.</i> Allergy, intolerance or something else?"),
    A("Maybe an intolerance … or coeliac disease."), T("Good. How do you explain the difference to a client – in two sentences?"),
    N("4B answers: allergy · intolerance · allergy · intolerance · allergy · intolerance"),
    FX("I’m <b>allergic to</b> nuts · I’m lactose <b>intolerant</b> (adjective) · I have lactose <b>intolerance</b> (noun).")]))
B.append(blk("41–47 min", "4C–4D · At the café + role-play", "Anna asks a waiter about allergens politely and clearly.",
    "<b>4C</b> Dialogue with 6 gaps. <b>4D</b> Role-play with a card: coeliac · nut allergy · lactose intolerant.", [
    N("4C answers: 1 contain · 2 without · 3 dairy-free · 4 intolerant · 5 cross-contamination · 6 free"),
    T("Now I’m the waiter. Here’s your card: your client is <b>coeliac</b>. Order for her – ask at least three questions."),
    N("Play a waiter who doesn’t know much: <i>Hmm, I think the soup is OK…</i> – she must ask again: <i>Could you check with the chef, please?</i> Swap the card and do it once more if time.")]))
B.append(blk("47–57 min", "5 · Final speaking: recommend a place", "Anna recommends a real café or restaurant for 1–2 minutes with 5–6 chunks and answers two follow-up questions.",
    "<b>Focus box</b> (what we practise · why · take away · outcomes). <b>5A</b> Plan in 5 points + phrase bank. <b>5B</b> Speak + chunk tracker. <b>5C</b> Telegram message (50–80 words) + model.", [
    T("You are a coach. I am your client Marta. I’m visiting your city this weekend, I’m lactose intolerant and I want to eat healthier. <i>Can you recommend a nice place to eat?</i>"),
    N("Give her 2 minutes to make notes in 5A (notes, not sentences). Then she speaks 1–2 minutes without stopping. Don’t interrupt."),
    T("Follow-up 1: <i>Is it expensive?</i> · Follow-up 2: <i>What if I don’t fancy fish?</i> (or: <i>Do I need to book?</i>)"),
    N("Tick 5B with her: which chunks did she really say? Goal 5–6. Then one improved second try (30 seconds) with two chunks she missed."),
    N("What she takes away: a ready recommendation she can reuse with real clients."), FX("Give 2–3 corrections after she finishes, not during.")]))
B.append(blk("57–60 min", "Wrap-up · homework", "Anna knows what she learned and what to do before the next lesson.", "", [
    T("What three new words or chunks will you use with your clients this week?"),
    N("Suggested homework: finish 5C (Telegram message to Marta, 50–80 words) on the page and press <b>Send to my teacher</b>; record a 1-minute voice message recommending a second place; add the compound nouns to her vocabulary list."),
    N("Next time: Roadmap 1A Exercises 4–11 (listening + noun phrases) or move on to 1B.")]))
plan = "".join("<tr><td>%s</td><td>%s</td></tr>" % p for p in PLAN)
html = (HEAD + '<body>\n<header><div class="w"><h1>Teacher’s Book · Roadmap B1+ 1A+ Nutrition &amp; allergies<small>Anna · General English B1+ · 60 minutes · our follow-up to 1A (plan from 7 Dec) · communicative + lexical</small></h1>'
        '<div class="meta"><a href="../lessons/roadmap-1a-nutrition.html?view" target="_blank" style="background:#b5306e;color:#fff;border-radius:99px;padding:3px 12px;font-size:13px;font-weight:700;text-decoration:none">Student page →</a>'
        '<span>Goal: recommend a place to eat</span><span>Lexis: compound nouns</span><span>Vocabulary: nutrition, allergies</span><span>Her angle: clients, food labels</span></div></div></header>\n'
        '<main class="w"><div class="plan"><b>Lesson plan</b><table>%s</table></div>%s</main>\n<footer>Valentyna Hordiienko · Middle Learning Architect</footer></body></html>' % (plan, "".join(B)))
open(os.path.join(OUT, "teacher/roadmap-1a-nutrition.html"), "w").write(html)
print("teacher", len(html))
