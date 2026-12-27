"""B1 2.1 Growing sectors · LESSON in two versions with ONE shared key vocabulary (the student chooses):
  miltech.html  – Ukraine's defence-tech boom      saas.html – the SaaSpocalypse (AI agents vs software)
Structure follows coursebook 2.1 page 1:1 (Lead-in 1–2 · 3A/B · 4 · 5 · Vocabulary 6–9 · Project 10A–C).
The coursebook video 2.1.1 is replaced by our own infographic news video (video/2-1-*.mp4, make_video_2_1.py, scripts in b1_2_1_scripts.py).
Usage: build_b1_2-1.py OUTDIR CODE"""
import sys, os, random, json
from bp_page import tagged, fb, sel, inp, ta, ctl
from b1_2_1_scripts import MILTECH, SAAS

OUTDIR = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
os.makedirs(OUTDIR, exist_ok=True)

def X(n, l=""): return '<b class="x">%s</b>%s ' % (n, "<b>%s</b>" % l if l else "")
def card(h, bg="#fbfbfd", bd="#c9cbe8", mt=12): return '<div class="card" style="margin-top:%dpx;background:%s;border-left:4px solid %s">%s</div>' % (mt, bg, bd, h)
def mbtn(i, txt, label="Show ideas"):
    return '<button class="btn l" onclick="model(\'%s\')" style="margin-top:6px">%s</button><div class="model" id="%s">%s</div>' % (i, label, i, txt)
def audio(f, label):
    return ('<div class="card" style="background:#f4f6ff;border-left:4px solid #5b5fc7;margin:10px 0">🎧 <b>%s</b><br>'
            '<audio controls preload="none" style="width:100%%;max-width:560px;margin-top:6px" src="audio/%s"></audio>'
            '<div class="hint">Tip: you can change the speed in the player (⋮ → Playback speed).</div></div>') % (label, f)
def script(sc):
    return ('<details style="margin-top:14px"><summary style="cursor:pointer;color:#2a5fb0;font-weight:600">📄 Video script (open after Exercise 4)</summary><div class="card" style="line-height:1.7">%s</div></details>'
            % " ".join(t for t, _ in sc))
def video(f, label):
    return ('<div class="card" style="background:#f4f6ff;border-left:4px solid #5b5fc7;margin:10px 0">🎬 <b>%s</b><br>'
            '<video controls preload="metadata" playsinline poster="video/%s" style="width:100%%;max-width:720px;margin-top:8px;border-radius:10px;background:#faf8f5" src="video/%s"></video>'
            '<div class="hint">Subtitles are in the video · speed: ⋮ → Playback speed.</div></div>') % (label, f.replace(".mp4", "_poster.png"), f + "?v=2")
def qs(items): return "".join('<div class="row">%d %s</div>' % (i + 1, q) for i, q in enumerate(items))
def v(*a):
    out = []
    for s in a:
        for x in (s, s.replace("’", "'"), s.replace("'", "’")):
            if x not in out: out.append(x)
    return out

# ---------- shared parts (same key vocabulary in both versions) ----------
SECT = ["primary", "secondary", "tertiary"]
IND = ["finance", "tourism", "manufacturing", "mining", "agriculture", "transportation", "automotive", "retail"]
G8 = [("bank, neobank app, insurance agent", "finance", "tertiary"),
      ("hotel chain, booking platform, cruise ship", "tourism", "tertiary"),
      ("furniture maker, drone factory, textile manufacturing", "manufacturing", "secondary"),
      ("coal mining, gas extraction, lithium mining", "mining", "primary"),
      ("animal farming, crop growing, wine producing", "agriculture", "primary"),
      ("airline, courier service, port", "transportation", "tertiary"),
      ("car factory, EV battery plant, robotaxi maker", "automotive", "secondary"),
      ("online shop, supermarket, coffee chain", "retail", "tertiary")]
D7 = [("This involves using <b>raw materials</b> to develop and build products. Examples include the manufacturing and construction industries.", "B Secondary"),
      ("Also called the <b>service sector</b>, this includes all the commercial services that connect products and services with consumers: finance, retail, tourism, transportation, IT, education and health care.", "C Tertiary"),
      ("This involves working with basic materials: for example, <b>extraction</b> of raw materials, agriculture and fishing.", "A Primary")]
BOX6 = ["automotive", "manufacturing", "retail", "service sector", "transportation"]

VOC = [("Sectors", ["the primary sector", "the secondary sector", "the tertiary sector", "the service sector", "raw materials", "extraction"]),
       ("Industries", ["automotive", "manufacturing", "construction", "retail", "transportation", "finance", "a plant (= a factory)"]),
       ("Business words", ["a global player", "market share", "to pioneer", "to release (a product)", "reliable", "innovative", "a joint venture", "an investor"]),
       ("Growth & change", ["to scale up", "demand", "production capacity", "to export", "to disrupt", "a start-up"])]

WHY_SHARED = {}
R8 = ["they all manage money", "they all serve travellers", "they all make things in factories", "they all take raw materials out of the ground",
      "they all grow plants or keep animals", "they all move people or goods", "they all make cars or car parts", "they all sell to consumers"]
S8 = {"primary": "taken from nature → <b>primary</b>", "secondary": "made in factories → <b>secondary</b>", "tertiary": "a service → <b>tertiary</b>"}
for i, (g, ind, sec) in enumerate(G8):
    WHY_SHARED["i8_%d" % (i + 1)] = "%s → <b>%s</b>" % (R8[i], ind)
    WHY_SHARED["s8_%d" % (i + 1)] = S8[sec]
for i in range(3): WHY_SHARED["m7_%d" % (i + 1)] = "Key words: <i>raw materials → build</i> = secondary; <i>service, consumers</i> = tertiary; <i>extraction, agriculture</i> = primary."

def build(ver):
    K = {}; WHY = dict(WHY_SHARED); R = random.Random(21)
    def sels(prefix, items, opts, w=150, shuffle=False):
        h = ""
        for i, (txt, ans) in enumerate(items):
            k = "%s_%d" % (prefix, i + 1); K[k] = ans if isinstance(ans, list) else [ans]
            o = list(opts); R.shuffle(o) if shuffle else None
            body = txt.replace("___", sel(k, o, w)) if "___" in txt else txt + " &nbsp;→ " + sel(k, o, w)
            h += '<div class="row">%d %s%s</div>' % (i + 1, body, fb(k))
        return h + ctl(prefix)
    def gaps(prefix, items, w=170):
        h = ""
        for i, (txt, ans) in enumerate(items):
            k = "%s_%d" % (prefix, i + 1); K[k] = ans
            h += '<div class="row">%d %s%s</div>' % (i + 1, txt.replace("___", inp(k, w)), fb(k))
        return h + ctl(prefix)

    if ver == "miltech":
        TITLE, SUB = "Growing sectors: Ukraine’s defence tech", "Version A · MilTech"
        L1 = ("Think about Ukraine’s economy <b>before 2022</b> and <b>today</b>. What images represent it? (fields of wheat? steel plants? IT offices? drone workshops?) "
              "What other images would you choose to show a foreign investor?")
        Q2 = ["In what ways is Ukraine’s economy traditional, and in what ways is it very modern?",
              "How has Ukrainian IT had an impact on the world? Give examples.",
              "How has Ukraine’s defence industry changed since 2022? Give examples you know.",
              "What do these Ukrainian companies make or do?"]
        COMP = "Brave1 · Grammarly (Superhuman) · MacPaw · monobank · Wild Hornets · General Cherry · Nova Poshta"
        L3 = [("agriculture", "yes"), ("steel", "yes"), ("IT", "yes"), ("banking", "no"), ("tourism", "no"), ("defence technology", "yes")]
        AUD, SC = "2-1-miltech.mp4", MILTECH
        T4 = [("Before 2022, Ukraine had about five hundred drone companies.", "False", "About <b>ten</b>. Now there are around five hundred."),
              ("The industry’s production capacity is now about thirty-five times bigger than before.", "True", "From $1 billion to about $35 billion."),
              ("In 2025, Ukrainian factories produced around four million drones.", "True", "Yes – and the plan for this year is more than seven million."),
              ("Ukraine started exporting defence products in 2022.", "False", "Exports opened in <b>February 2026</b>, for the first time since the full-scale invasion."),
              ("A Ukrainian-German joint venture is producing drones in Germany.", "True", "Yes – some companies have already started production abroad."),
              ("Brave1 is a private bank that gives loans to start-ups.", "False", "It’s a <b>state platform</b>: it helps start-ups test ideas and find investors."),
              ("According to many experts, the drone itself is more valuable than its software.", "False", "The opposite: the real value is the <b>software</b> inside."),
              ("Companies can easily find software developers.", "False", "They <b>can’t</b> find enough engineers, especially software developers.")]
        Q5 = ["According to the report, why did Ukraine decide to open exports?",
              "What makes this industry different from a ‘classic’ defence company? Think about speed and feedback.",
              "The report says the real value is the software. As a senior .NET engineer – would you work in defence tech? Why / why not?"]
        E6 = [("Before 2022, IT was one of the strongest parts of Ukraine’s ___ – companies sold services, not products you can touch.", v("service sector")),
              ("Today defence tech is the fastest-growing ___ industry in the country: factories produced about four million drones in 2025.", v("manufacturing")),
              ("Many drone makers use the same suppliers and production lines as the ___ industry – the people who make car parts.", v("automotive")),
              ("Export is not only about making products – you also need reliable ___ to move them safely to the new export centres in Europe.", v("transportation")),
              ("You can’t buy these products in ___ shops: the only customers are governments.", v("retail"))]
        Q9 = ["Which sectors and industries were important for Ukraine in the past? Which are important now?",
              "Some industries declined after 2022 (e.g. metallurgy in the east). Do you know why? Which ones grew?",
              "Defence tech is a <b>secondary</b> sector industry – or is it? Where would you put a company that only writes software for drones?"]
        P10 = ("Research <b>one Ukrainian company in a growing industry</b> (defence tech, IT, agri-tech, energy, logistics). Find out: a description of the industry · the size of the company · "
               "the number of employees · its economic impact. Prepare a short presentation for foreign investors. Write <b>100–120 words</b>.")
        P10C = "Which industry will have a bigger impact on Ukraine’s economy in five years: IT or defence tech? Why?"
        MOD5 = ("1 The industry can produce more than the state can buy – exports bring money and investors. "
                "2 Short feedback loop: soldiers test → developers change the software → update within weeks. "
                "3 Your own opinion: salary, mission, ethics, interesting problems, security clearance…")
    else:
        TITLE, SUB = "Growing sectors: is software dead?", "Version B · SaaSpocalypse"
        L1 = ("Think about the <b>software industry</b>. What images represent it? (a Silicon Valley campus? a Jira board? a server room? an AI chat window?) "
              "What other images would you choose to show how it is changing <b>right now</b>?")
        Q2 = ["In what ways is the software business traditional, and in what ways is it very modern?",
              "How has SaaS (software as a service) changed the way companies work? Give examples.",
              "How have AI agents had an impact on your work this year? Give examples.",
              "What do these companies make or do?"]
        COMP = "Salesforce · ServiceNow · Atlassian · HubSpot · Snowflake · Nvidia · Anthropic"
        L3 = [("legal services", "yes"), ("agriculture", "no"), ("project management tools", "yes"), ("energy", "no"), ("AI infrastructure", "yes"), ("tourism", "no")]
        AUD, SC = "2-1-saas.mp4", SAAS
        T4 = [("For many years, SaaS was seen as a reliable business.", "True", "‘One of the most reliable businesses in the world’."),
              ("About one trillion dollars disappeared from software companies in around a month.", "True", "Between mid-January and mid-February."),
              ("Microsoft’s shares did not fall.", "False", "Even Microsoft fell by <b>more than ten percent</b>."),
              ("The panic started after Anthropic released new AI agents.", "True", "Including one that automates legal work."),
              ("With seat-based pricing, a company pays one price for all its users.", "False", "It pays for <b>every user</b>, every month."),
              ("Nvidia’s CEO believes AI will replace software companies.", "False", "He called this idea ‘the most illogical thing in the world’."),
              ("Big tech companies are cutting their AI spending.", "False", "They spend <b>more than ever</b>: over $470 billion on AI infrastructure."),
              ("Many analysts think SaaS will change, not die.", "True", "Prices will move to paying for usage or results.")]
        Q5 = ["According to the report, why is seat-based pricing in danger?",
              "Why do some companies build their own tools with AI instead of buying SaaS? What are the risks?",
              "As a head of a team – which SaaS tool would you replace with an AI agent tomorrow, and which one never? Why?"]
        E6 = [("Software is part of the ___ – companies sell a service, not a product you can touch.", v("service sector")),
              ("AI agents already help ___ companies answer customers and manage online shops.", v("retail")),
              ("Unlike ___, software doesn’t need factories or raw materials – that’s why its margins were so high.", v("manufacturing")),
              ("In the ___ industry, a modern car runs on more than 100 million lines of code.", v("automotive")),
              ("Even ___ companies, like airlines and delivery firms, pay for dozens of SaaS tools.", v("transportation"))]
        Q9 = ["Which sectors and industries were important for IT companies in Ukraine in the past (outsourcing, product, gaming…)? Which are important now?",
              "Some software products declined this year. Do you know why? Which ones grew?",
              "Software is in the <b>tertiary</b> sector – but what about a company that makes AI chips? Or one that builds data centres?"]
        P10 = ("Research <b>one SaaS company</b> that your team uses (Jira, Slack, Salesforce, GitHub, Notion…). Find out: a description of the product and its industry · the size of the company · "
               "the number of employees · how AI is affecting it (risk or opportunity?). Prepare a short presentation for your CTO. Write <b>100–120 words</b>.")
        P10C = "Which of the companies will still be a global player in five years? Buy, hold or sell?"
        MOD5 = ("1 If one person with AI agents does the work of five, the customer needs fewer seats (= fewer paid users). "
                "2 Cheaper, faster, exactly what you need. Risks: support, security, who maintains it when the author leaves? "
                "3 Your own opinion – e.g. a reporting dashboard (easy to replace) vs. the source control or the CRM with years of data (hard to replace).")

    s1 = ('<div class="bsec">Lead-in</div>' +
          card('🎯 <b>Lesson outcome:</b> you can use vocabulary related to different sectors and industries which drive economic activity – and talk about how they are changing right now.', "#f4fbf6", "#3a9a5b", 0) +
          '<p class="ins" style="margin-top:18px">' + X(1) + L1 + '</p>' + ta("l1", "I would choose … because …", 70) +
          '<p class="ins" style="margin-top:22px">' + X(2) + 'Discuss these questions.</p>' + qs(Q2) +
          '<div class="card" style="text-align:center;margin:8px 0">%s</div>' % COMP + ta("l2", "1 … 2 … 3 … 4 …", 110))

    s2 = ('<div class="bsec">Video <span class="sub">News report 2.1.1 · %s</span></div>' % SUB +
          '<p class="ins">' + X(3, "A") + 'Look at the list of industries. Which ones do you predict will appear in a video about this topic? Choose <b>yes</b> or <b>no</b>.</p>' +
          sels("p3", [(a, b) for a, b in L3], ["yes", "no"], 90).replace('<div class="ctl">', '<p class="ins" style="margin-top:14px">' + X(3, "B") +
          'Watch the video and check your predictions. Then press <b>Check</b>.</p>' + video(AUD, "Video 2.1.1 · Business Today") + '<div class="ctl">', 1))
    for i, (a, b) in enumerate(L3): WHY["p3_%d" % (i + 1)] = "Watch the first 30 seconds again. · Подивись початок ще раз."

    s3 = ('<div class="bsec">Video <span class="sub">True or false?</span></div>' +
          '<p class="ins">' + X(4) + 'Decide if these sentences are true (T) or false (F). Watch the video again and check. Then correct the false sentences.</p>' +
          video(AUD, "Video 2.1.1 · Business Today") + sels("t4", [(t, a) for t, a, _ in T4], ["True", "False"], 110) +
          '<p class="ins" style="margin-top:18px">Correct the false sentences.</p>' + ta("t4c", "1 Before 2022 … / 3 …", 90) + script(SC))
    for i, (_, a, why) in enumerate(T4): WHY["t4_%d" % (i + 1)] = why

    s4 = ('<div class="bsec">Discussion</div>' +
          '<p class="ins">' + X(5) + 'Discuss the questions.</p>' + qs(Q5) + ta("d5", "1 … 2 … 3 …", 110) + mbtn("m5", MOD5))

    s5 = ('<div class="bsec">Vocabulary <span class="sub">Sectors and industries</span></div>' +
          '<p class="ins">' + X(6) + 'Complete the sentences about the topic using the words and phrases in the box.</p>' +
          '<div class="card" style="text-align:center;margin:8px 0">%s</div>' % " · ".join(BOX6) + gaps("v6", E6))
    for i, (t, a) in enumerate(E6): WHY["v6_%d" % (i + 1)] = "Look at the context: services? making things? cars? moving things? shops? · Подивись на контекст."

    s6 = ('<div class="bsec">Vocabulary <span class="sub">Economic sectors</span></div>' +
          '<p class="ins">' + X(7) + 'Match the three economic sectors (A–C) with the descriptions (1–3).</p>' +
          '<div class="card" style="margin:8px 0"><b>A</b> Primary → <b>B</b> Secondary → <b>C</b> Tertiary</div>' +
          sels("m7", D7, ["A Primary", "B Secondary", "C Tertiary"], 140))

    rows8 = ""
    for i, (g, ind, sec) in enumerate(G8):
        ki, ks = "i8_%d" % (i + 1), "s8_%d" % (i + 1); K[ki] = [ind]; K[ks] = [sec]
        rows8 += '<div class="row">%d %s &nbsp;→ %s %s%s%s</div>' % (i + 1, g, sel(ki, IND, 150), sel(ks, SECT, 110), fb(ki), fb(ks))
    s7 = ('<div class="bsec">Vocabulary <span class="sub">Industry + sector</span></div>' +
          '<p class="ins">' + X(8) + 'Write the correct industry and sector next to each group (1–8).</p>' + rows8 +
          '<div class="ctl"><button class="btn" onclick="chkSet(\'i8\');chkSet(\'s8\')">Check</button><span class="res" id="r_i8"></span> <span class="res" id="r_s8"></span></div>')

    s8 = ('<div class="bsec">Discussion</div>' +
          '<p class="ins">' + X(9) + 'Look at the types of businesses in Exercise 8 and discuss the questions.</p>' + qs(Q9) + ta("d9", "1 … 2 … 3 …", 110))

    s9 = ('<div class="bsec">Project <span class="sub">Research sectors and industries</span></div>' +
          '<p class="ins">' + X(10, "A") + P10 + '</p>' +
          card('🧩 <b>Useful language:</b> <i>X is a global player in … · It has about … employees · It accounts for …% of … · It pioneered … · '
               'Its market share is … · It is growing fast because … · The main risk is …</i>', "#fffdf2", "#d9b84a") +
          ta("p10", "Company: …\nIndustry / sector: …\nSize: …\nEmployees: …\nImpact: …", 150) +
          '<p class="ins" style="margin-top:22px">' + X(10, "B") + 'Give your presentation (2 minutes). Record a voice message in Telegram or present it in class.</p>' +
          '<p class="ins" style="margin-top:18px">' + X(10, "C") + 'Listen to your teacher’s / partner’s presentation. ' + P10C + '</p>' + ta("p10c", "I think … because …", 70))

    SK = {"p3": "listening", "t4": "listening", "v6": "vocabulary", "m7": "vocabulary", "i8": "vocabulary", "s8": "vocabulary"}
    lab = "Lesson A · MilTech" if ver == "miltech" else "Lesson B · SaaS"
    html = tagged(SK)("2.1", TITLE, "LESSON · " + ("A" if ver == "miltech" else "B"), "Learners can use vocabulary related to different sectors and industries which drive economic activity.",
                      "BP B1 2.1 · " + lab, CODE,
                      [("1–2", s1), ("3", s2), ("4", s3), ("5", s4), ("6", s5), ("7", s6), ("8", s7), ("9", s8), ("10 Project", s9)], K, VOC)
    html = html.replace("</body>", "<script>window.WHY=%s</script></body>" % json.dumps(WHY, ensure_ascii=False), 1)
    open(os.path.join(OUTDIR, ver + ".html"), "w").write(html)

for ver in ("miltech", "saas"): build(ver)
os.makedirs(os.path.join(OUTDIR, "video"), exist_ok=True)
import shutil
for f in ("2-1-miltech.mp4", "2-1-miltech_poster.png", "2-1-saas.mp4", "2-1-saas_poster.png"):
    shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), "video", "b1_2-1", f), os.path.join(OUTDIR, "video", f))
print("ok", OUTDIR)
