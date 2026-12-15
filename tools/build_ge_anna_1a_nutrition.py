"""Anna (ge-anna) · Roadmap B1+ 1A follow-up lesson: chunks homework check, compound nouns, nutrition, allergies,
final speaking = recommend a café/restaurant with 5–6 chunks. Writes lessons/roadmap-1a-nutrition.html and teacher/roadmap-1a-nutrition.html.
Usage: python3 build_ge_anna_1a_nutrition.py /path/to/ge-anna"""
import sys, os, json
from bp_page import page, fb, sel, inp, ta, ctl, radios, SELF

OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/ge-anna"
CODE = "2e1bfecb13d88ed771d4b108fa75cdd3"
LESSON = "GE B1+ 1A+ Nutrition & allergies · Lesson"
K, H = {}, {}

def ins(n, l, txt, top=True):
    return '<p class="ins"%s><b class="x">%s</b><b>%s</b> %s</p>' % (' style="margin-top:22px"' if top else "", n, l, txt)
def card(x): return '<div class="card" style="background:#fbfbfd">%s</div>' % x
def row(n, html, k): return '<div class="row"><b class="w">%s</b> %s%s</div>' % (n, html, fb(k))

# ---------- 1 Homework check: chunks ----------
C1 = [("The café round the corner is cheap, but the food is __ quality.", ["top"], "top q… = the best quality"),
      ("On Friday nights it’s always __ – we couldn’t find a table.", ["packed"], "= very full of people"),
      ("We waited __ for our food – almost an hour.", ["ages"], "wait … = ждать вечность"),
      ("I asked for no cheese, but they got my order __ again.", ["wrong"], "get the order …"),
      ("The menu is small, but there’s __ of choice for vegetarians.", ["plenty"], "… of choice = большой выбор"),
      ("Ten euros for soup, a main and coffee – that’s really good __.", ["value"], "good … (for money)"),
      ("Last year they put __ the prices by 20%.", ["up"], "put … the prices = поднять цены"),
      ("It’s very popular, so you need to book __ advance.", ["in"], "book … advance"),
      ("I don’t __ eating sushi tonight – let’s have soup.", ["fancy"], "= I don’t want, + -ing"),
      ("My client is allergic __ peanuts.", ["to"], "allergic + preposition")]
s1 = (ins("1", "A", "<b>Today:</b> we check your restaurant chunks, then learn to talk like a nutrition coach: <b>compound nouns</b> (<i>a food label, blood sugar</i>), "
      "<b>nutrition</b> words (<i>high in fibre, added sugar</i>) and <b>allergies vs intolerances</b>. At the end you <b>recommend a café or restaurant</b> to a client – "
      "with 5–6 chunks. You need this every week with clients.", top=False) +
      ins("1", "B", "<b>Homework check.</b> Say the sentence aloud with the full chunk, then type the missing word. Don’t look at the homework!"))
for i, (t, a, h) in enumerate(C1):
    k = "c1_%d" % (i + 1); K[k] = a; H[k] = h
    s1 += row(i + 1, t.replace("__", inp(k, 110)), k)
s1 += ctl("c1")
F1 = [("Habit:", ["I don’t often eat out.", "I’m not often eating out."], "I don’t often eat out.", "A habit → present simple, not -ing."),
      ("How often:", ["once per week", "once a week"], "once a week", "once / twice <b>a</b> week · once <b>every</b> two months."),
      ("Comparative:", ["the most healthy", "the healthiest"], "the healthiest", "Short adjective (healthy) → the health<b>iest</b>."),
      ("Chunk:", ["plenty of choice", "plenty choice"], "plenty of choice", "plenty <b>of</b> choice – keep the whole chunk."),
      ("Chunk:", ["Does that suit you?", "Does that suits you?"], "Does that suit you?", "After does → base verb: suit."),
      ("to or -ing:", ["It’s hard to continue.", "It’s hard continuing."], "It’s hard to continue.", "it is + adjective + <b>to</b>.")]
s1 += ins("1", "C", "<b>Your patterns from 7 Dec.</b> Choose the natural option.")
for i, (lab, opts, a, h) in enumerate(F1):
    k = "f1_%d" % (i + 1); K[k] = [a]; H[k] = h
    s1 += row(i + 1, '<i>%s</i> %s' % (lab, sel(k, opts, 260)), k)
s1 += ctl("f1")
s1 += (ins("1", "D", "<b>Your two places.</b> Tell your teacher about your good place and your bad place from the homework (about 1 minute each). Speak – don’t read! Your teacher ticks the chunks she hears.") +
       card("plenty of choice · book in advance · waited ages · got our order wrong · top quality · good value · reasonably priced · put up the prices · packed · I don’t fancy … · allergic to · decent") +
       ta("w1d", "Chunks I used: … · The chunk I forgot: …", 70))

# ---------- 2 Compound nouns ----------
s2 = (ins("2", "A", "<b>Compound nouns</b> – read the rules and the examples.", top=False) +
      '<div class="gbox"><div class="gh">Compound nouns = noun + noun</div>'
      '<p><b>1</b> The first noun says <b>what kind</b> or <b>what for</b>: a <b>food</b> diary (a diary for food) · a <b>salad</b> bowl (a bowl for salad) · <b>blood</b> sugar.</p>'
      '<p><b>2</b> The first noun is usually <b>singular</b>, like an adjective: a <b>vegetable</b> soup (not <s>vegetables soup</s>) · a <b>two-week</b> plan (not <s>two-weeks</s>).</p>'
      '<p><b>3</b> Stress is on the <b>first</b> noun: a <b>FOOD</b> label · <b>JUNK</b> food · <b>POR</b>tion size.</p>'
      '<p><b>4</b> Container or content? a <b>coffee cup</b> = a cup for coffee (maybe empty) · a <b>cup of coffee</b> = a cup with coffee in it.</p>'
      '<p><b>5</b> Spelling: two words (food diary), one word (seafood, breakfast) or a hyphen (meal-prep is also OK). Learn each one as a chunk.</p></div>')
C2 = [("Every Sunday I make a big __.", ["vegetables soup", "vegetable soup"], "vegetable soup", "Rule 2: the first noun is singular."),
      ("My client follows a __.", ["two-week meal plan", "two-weeks meal plan"], "two-week meal plan", "Rule 2: two-week, no -s."),
      ("I’m thirsty. Can I have __, please?", ["a tea cup", "a cup of tea"], "a cup of tea", "Rule 4: you want the tea in the cup."),
      ("Put the tomatoes in the big __.", ["bowl of salad", "salad bowl"], "salad bowl", "Rule 4: a bowl for salad."),
      ("Before you buy it, check the __.", ["food label", "label of food"], "food label", "Rule 1: noun + noun, not ‘of’."),
      ("White bread can quickly raise your __.", ["sugar of blood", "blood sugar"], "blood sugar", "Rule 1: blood sugar."),
      ("I’m really hungry – I’d like __, please.", ["a plate of pasta", "a pasta plate"], "a plate of pasta", "Rule 4: the food on the plate."),
      ("Write down everything you eat in a __.", ["diary of food", "food diary"], "food diary", "Rule 1: what kind of diary?")]
s2 += ins("2", "B", "Choose the correct form.")
for i, (t, opts, a, h) in enumerate(C2):
    k = "cn_%d" % (i + 1); K[k] = [a]; H[k] = h
    s2 += row(i + 1, t.replace("__", sel(k, opts, 210)), k)
s2 += ctl("cn")
C3 = [("A burger and chips every day? That’s junk __.", ["food"]), ("A healthy portion __ of pasta is about one fist.", ["size"]),
      ("At 4 p.m. a lot of people get sugar __.", ["cravings", "craving"]), ("Milk, cheese and yoghurt are dairy __.", ["products", "product"]),
      ("Write a shopping __ before you go to the supermarket.", ["list"]), ("Always read the food __: the first ingredient is the main one.", ["label"]),
      ("People with diabetes check their blood __ every day.", ["sugar"]), ("Meal __ on Sunday saves time and money in the week.", ["prep"])]
s2 += ins("2", "C", "Complete the coach’s sentences with the second noun from the box. Then say each compound aloud – stress on the first noun.") + '<div class="box">cravings · food · label · list · prep · products · size · sugar</div>'
for i, (t, a) in enumerate(C3):
    k = "cm_%d" % (i + 1); K[k] = a; H[k] = "Which word from the box goes with the first noun?"
    s2 += row(i + 1, t.replace("__", inp(k, 110)), k)
s2 += ctl("cm")
s2 += (ins("2", "D", "<b>Coach talk.</b> Choose three compound nouns from this page and tell your teacher how you use them with clients. Then write them here.") +
       ta("w2d", "I ask my clients to keep a food diary because … · We talk about portion size when …", 80))

# ---------- 3 Nutrition: reading ----------
ART = ('<div class="art"><h3>How to read a food label in 60 seconds</h3><div class="sub2">A nutrition coach’s blog</div>'
       '<p>Clients often ask me: “Is this protein bar healthy?” My answer: read the label first.</p>'
       '<p class="sh"><span class="num">1</span>Start with the ingredients list</p><p>Ingredients are in order of weight, so the first one is the main one. If sugar is in the top three, put the product back.</p>'
       '<p class="sh"><span class="num">2</span>Use the numbers per 100 g</p><p>Compare products per 100 g, not per <b>serving</b>. A “serving” on the packet is often tiny.</p>'
       '<p class="sh"><span class="num">3</span>Check the sugar</p><p>“Total sugar” includes natural sugar from fruit and milk. <b>Added sugar</b> is the one to watch, and it has many names: syrup, dextrose, fructose.</p>'
       '<p class="sh"><span class="num">4</span>Look for fibre and protein</p><p>Food that is <b>rich in fibre</b> and protein keeps you full for longer. <b>Whole grain</b> bread is a better choice than white bread, which is <b>high in</b> starch and <b>low in</b> fibre.</p>'
       '<p class="sh"><span class="num">5</span>Watch the fat, but don’t fear it</p><p><b>Saturated fat</b> (butter, fatty meat, palm oil) is the one to limit. Fat from fish, nuts and olive oil gives you important <b>nutrients</b>.</p>'
       '<p class="sh"><span class="num">6</span>Check the allergens</p><p>In the EU, the 14 main allergens – for example nuts, milk, gluten and eggs – are in <b>bold</b> in the ingredients list. “May contain traces of nuts” means the product is made in a factory that also uses nuts. '
       'And remember: the longer the list, the more <b>processed</b> the food usually is.</p></div>')
s3 = ins("3", "A", "Read the blog post. What is the main idea? Choose one.", top=False) + ART
K["r3a_1"] = ["b"]; H["r3a_1"] = "Look at the title and the first two lines."
s3 += '<div class="row">' + radios("r3a_1", [("a", "a  Protein bars are always unhealthy."), ("b", "b  The label tells you quickly if a product is a good choice."), ("c", "c  You should never eat fat or sugar.")]) + fb("r3a_1") + '</div>' + ctl("r3a", "chkRad")
TF = [("The first ingredient is the one there is most of.", "True", "Part 1: in order of weight."), ("It’s better to compare products per serving.", "False", "Part 2: per 100 g."),
      ("Total sugar and added sugar are the same thing.", "False", "Part 3: total sugar includes natural sugar."), ("Fibre and protein help you feel full for longer.", "True", "Part 4."),
      ("All fat is bad for you.", "False", "Part 5: limit saturated fat; fish and nuts are good."), ("In the EU, allergens are in bold in the ingredients list.", "True", "Part 6.")]
s3 += ins("3", "B", "True or false?")
for i, (t, a, h) in enumerate(TF):
    k = "r3b_%d" % (i + 1); K[k] = [a]; H[k] = h
    s3 += row(i + 1, t + " " + sel(k, ["True", "False"], 100), k)
s3 += ctl("r3b")
MEAN = {"a": "the part of plants that helps digestion", "b": "fat from butter and fatty meat", "c": "sugar that the producer puts in", "d": "made with the whole seed, not white flour",
        "e": "changed a lot in a factory, with additives", "f": "things in food that your body needs (vitamins, minerals…)", "g": "containing a lot of", "h": "one portion that the producer suggests"}
WORDS = [("fibre", "a"), ("saturated fat", "b"), ("added sugar", "c"), ("whole grain", "d"), ("processed", "e"), ("nutrients", "f"), ("high in / rich in", "g"), ("a serving", "h")]
order = ["e", "h", "a", "g", "c", "f", "b", "d"]
lab = {m: "abcdefgh"[i] for i, m in enumerate(order)}
s3 += ins("3", "C", "Match the words from the text with their meanings.") + card("".join('<div style="margin:3px 0"><b>%s</b> %s</div>' % (lab[m], MEAN[m]) for m in order))
for i, (w, m) in enumerate(WORDS):
    k = "r3c_%d" % (i + 1); K[k] = [lab[m]]; H[k] = "Find <b>%s</b> in the text and read the sentence around it." % w
    s3 += row(i + 1, "<b>%s</b> %s" % (w, sel(k, list("abcdefgh"), 70)), k)
s3 += ctl("r3c")
s3 += (ins("3", "D", "<b>Coach talk.</b> Describe three foods you often recommend or don’t recommend. Use <b>high in · low in · rich in · full of · processed</b>.") +
       card("<i>Herring is rich in omega-3 and protein. · Most protein bars are high in added sugar. · White rice is full of starch and low in fibre.</i>") +
       ta("w3d", "… is rich in … · … is high in … but low in …", 80))

# ---------- 4 Allergies vs intolerance ----------
s4 = (ins("4", "A", "<b>Allergy or intolerance?</b> Read the table. Which one does Nina from the last lesson have (“I can’t eat bread and things like that”)?", top=False) +
      '<table class="tbl"><tr><th></th><th>Allergy</th><th>Intolerance</th></tr>'
      '<tr><td><b>What reacts?</b></td><td>the immune system</td><td>the digestive system</td></tr>'
      '<tr><td><b>How much food?</b></td><td>even a tiny amount</td><td>depends on the amount</td></tr>'
      '<tr><td><b>Symptoms</b></td><td>fast: a rash, swelling, can’t breathe – can be life-threatening</td><td>slow: bloating, stomach ache, feeling tired</td></tr>'
      '<tr><td><b>What to do</b></td><td>avoid it 100%, carry an EpiPen</td><td>eat less, choose lactose-free / gluten-free</td></tr>'
      '<tr><td><b>Examples</b></td><td>a peanut allergy, a shellfish allergy</td><td>lactose intolerance, gluten sensitivity</td></tr></table>'
      '<div class="gbox"><div class="gh">Chunks</div><p>I’m <b>allergic to</b> nuts · I have a <b>(severe) allergy to</b> shellfish · I’m <b>lactose intolerant</b> · I <b>can’t tolerate</b> gluten · '
      '<b>gluten-free</b> / <b>dairy-free</b> / <b>nut-free</b> · <b>may contain traces of</b> nuts · have a <b>reaction</b> · <b>break out in a rash</b> · <b>cross-contamination</b> (allergen gets into food from a knife, a board, oil)</p>'
      '<p><b>Coeliac disease</b> /ˈsiːliæk/ is different again: the body attacks itself when you eat gluten, so the person must eat <b>strictly gluten-free</b>.</p></div>' +
      ta("w4a", "I think Nina has … because …", 50))
A4 = [("Tom ate one peanut and his face started to swell.", "allergy"), ("Milk gives me bloating, but a little in my coffee is OK.", "intolerance"),
      ("She carries an EpiPen everywhere.", "allergy"), ("After a big plate of pasta I feel heavy and tired for hours.", "intolerance"),
      ("A knife that touched shrimp is enough to cause a reaction.", "allergy"), ("I can eat a bit of cheese, but not a whole pizza.", "intolerance")]
s4 += ins("4", "B", "Allergy or intolerance?")
for i, (t, a) in enumerate(A4):
    k = "a4b_%d" % (i + 1); K[k] = [a]; H[k] = "Tiny amount + fast or dangerous → allergy. Depends on the amount + stomach → intolerance."
    s4 += row(i + 1, t + " " + sel(k, ["allergy", "intolerance"], 130), k)
s4 += ctl("a4b")
D4 = [("contain", ["include", "contain", "consist"], "Does it … nuts? = are there nuts in it?"), ("without", ["no", "except", "without"], "make it … the pesto"),
      ("dairy-free", ["free dairy", "dairy-free", "without dairy-free"], "noun + -free: gluten-free, dairy-free"), ("intolerant", ["intolerance", "allergic", "intolerant"], "I’m lactose + adjective"),
      ("cross-contamination", ["cross-contamination", "cross-allergy", "contamination cross"], "allergen gets in from a knife, board or oil"), ("free", ["less", "free", "without"], "gluten-…")]
def d(i): k = "a4c_%d" % (i + 1); K[k] = [D4[i][0]]; H[k] = D4[i][2]; return '<sup>%d</sup>%s' % (i + 1, sel(k, D4[i][1], 170))
s4 += (ins("4", "C", "<b>At the café.</b> You are having lunch with your client Marta. Complete what you say to the waiter.") +
       '<div class="dlg"><p><b>Waiter:</b> Are you ready to order?</p>'
       '<p><b>You:</b> Yes. My friend has a nut allergy. Does the pesto %s nuts?</p><p><b>Waiter:</b> I’m afraid so – it has pine nuts.</p>'
       '<p><b>You:</b> Could you make the pasta %s the pesto?</p><p><b>Waiter:</b> Sure, we can do it with tomato sauce.</p>'
       '<p><b>You:</b> And is the tomato sauce %s? She’s also lactose %s.</p><p><b>Waiter:</b> Yes, there’s no cream or butter in it.</p>'
       '<p><b>You:</b> Great. One more thing: is the pasta cooked near nuts? We need to avoid %s.</p><p><b>Waiter:</b> I’ll check with the chef.</p>'
       '<p><b>You:</b> Thanks. And do you have any gluten-%s desserts?</p><p><b>Waiter:</b> Yes, the chocolate cake is gluten-free.</p></div>' % tuple(d(i) for i in range(6)) +
       "".join(fb("a4c_%d" % (i + 1)).replace('<span class="h">', '<sup>%d</sup> <span class="h">' % (i + 1)) for i in range(6)) + ctl("a4c") +
       ins("4", "D", "<b>Role-play.</b> Your teacher is the waiter. Order for a client – your teacher gives you a card: <b>coeliac</b> · <b>nut allergy</b> · <b>lactose intolerant</b>. Ask at least three questions.") +
       card("Does it contain …? · Is it made with …? · Could you make it without …? · Is the … gluten-free / dairy-free? · Is it cooked in the same oil as …? · What would you recommend for someone who can’t eat …?") +
       ta("w4d", "My client is … · I asked: …", 60))

# ---------- 5 Final speaking: recommend a place ----------
CH = ["plenty of choice", "book in advance", "packed", "good value", "reasonably priced", "top quality", "waited ages", "got the order wrong",
      "put up the prices", "fancy + -ing", "allergic to / intolerant", "gluten-free / dairy-free", "a … with … / a place to …", "decent"]
s5 = ('<div class="focus"><table><tr><th>What we practise</th><td>Recommending a café or restaurant to a client: what kind of place it is, why it suits her, what to order and one practical tip.</td></tr>'
      '<tr><th>Why</th><td>Clients ask you “Where can I eat?” all the time – and you answer with their allergy, their goals and their budget in mind.</td></tr>'
      '<tr><th>You take away</th><td>A 1–2 minute recommendation with 5–6 chunks that you can reuse with any client, plus a short message in Telegram.</td></tr>'
      '<tr><th>Outcomes</th><td>I can recommend a place to eat, explain why it suits someone with an allergy or intolerance, and use 5–6 restaurant chunks without looking.</td></tr></table></div>' +
      ins("5", "A", "<b>The situation.</b> Your client <b>Marta</b> (your teacher) is visiting your city this weekend. She is <b>lactose intolerant</b> and wants to eat healthier. She asks: <i>“Can you recommend a nice place to eat?”</i> "
          "Choose <b>one real café or restaurant</b> that you know. Make notes – not full sentences.", top=False) +
      '<div class="gbox"><div class="gh">Plan your answer</div><p><b>1 The place</b> – a noun phrase: <i>a small café with a terrace · a place to have a quick lunch · the fish restaurant where I went for my birthday</i></p>'
      '<p><b>2 Why it suits Marta</b> – <i>dairy-free options · plenty of choice · rich in protein · not processed</i></p><p><b>3 Price</b> – <i>good value · reasonably priced · a bit expensive, but top quality</i></p>'
      '<p><b>4 A tip</b> – <i>book in advance – it gets packed · service can be slow – once we waited ages</i></p><p><b>5 What to order / avoid</b> – <i>I’d go for … · I wouldn’t order … – it’s full of cream</i></p></div>' +
      card("<b>Recommending</b><br>You should definitely try … · I’d really recommend … · If you fancy fish, go to … · It’s a great place to … · The best thing there is … · "
           "Make sure you … · I wouldn’t order … – it’s quite heavy. · Just tell them you’re lactose intolerant – they’re very helpful.") +
      ta("w5a", "1 Place: … 2 Why: … 3 Price: … 4 Tip: … 5 Order / avoid: …", 110) +
      ins("5", "B", "<b>Speak (1–2 minutes).</b> Recommend the place to Marta. Then she asks you two questions. Tick the chunks you really used – the goal is <b>5–6</b>.") +
      '<div class="tracker" id="trk">' + "".join('<label><input type="checkbox" class="g" data-k="t5_%d"> %s</label>' % (i + 1, c) for i, c in enumerate(CH)) + '</div><div class="res" id="trkn"></div>' +
      ins("5", "C", "<b>Write it.</b> After the lesson Marta writes in Telegram: <i>“What was the name of that place again?”</i> Answer her in 50–80 words: the place, why it suits her, one tip. Use at least five chunks.") +
      ta("w5c", "Hi Marta! It’s called … It’s a … with … You should try … Just tell them … Make sure you …", 120) + '<div class="res" id="wc_w5c"></div>' +
      '<div class="ctl"><button class="btn l" onclick="model(\'m5\')">Show a model answer</button></div>'
      '<div class="model" id="m5">Hi Marta! It’s called Green Spoon – it’s a small café with a terrace near the market. It’s a great place to have a healthy lunch: there’s plenty of choice, and most dishes are dairy-free. '
      'I’d go for the salmon bowl – it’s rich in protein and really top quality. It’s reasonably priced, about 15 euros. Just tell them you’re lactose intolerant – they’re very helpful. '
      'Make sure you book in advance, because at lunchtime it gets packed. Enjoy!</div>' +
      '<div style="margin-top:20px">' + SELF % "How well can you recommend a place to eat to someone with an allergy or intolerance?" + '</div>')

SECTIONS = [("1 Chunks", s1), ("2 Compounds", s2), ("3 Nutrition", s3), ("4 Allergies", s4), ("5 Recommend", s5)]
VOC = [("Compound nouns", [("a food label", "/ˈfuːd ˌleɪbl/ — этикетка"), ("blood sugar", "/ˌblʌd ˈʃʊɡə/ — сахар в крови"), ("portion size", "/ˈpɔːʃn saɪz/ — размер порции"),
                           ("junk food", "/ˈdʒʌŋk fuːd/ — вредная еда"), ("dairy products", "/ˈdeəri ˌprɒdʌkts/ — молочные продукты"), ("a shopping list", "/ˈʃɒpɪŋ lɪst/ — список покупок"),
                           ("meal prep", "/ˈmiːl prep/ — заготовка еды"), ("a salad bowl / a bowl of salad", "— миска для салата / миска салата")]),
       ("Nutrition", [("nutrients", "/ˈnjuːtriənts/ — питательные вещества"), ("fibre", "/ˈfaɪbə/ — клетчатка"), ("added sugar", "/ˌædɪd ˈʃʊɡə/ — добавленный сахар"),
                      ("saturated fat", "/ˌsætʃəreɪtɪd ˈfæt/ — насыщенные жиры"), ("whole grain", "/ˈhəʊl ɡreɪn/ — цельнозерновой"), ("processed", "/ˈprəʊsest/ — переработанный"),
                      ("high in / low in / rich in", "— с высоким / низким содержанием / богат"), ("a serving", "/ˈsɜːvɪŋ/ — порция (на упаковке)")]),
       ("Allergies", [("allergic to", "/əˈlɜːdʒɪk tə/ — аллергия на"), ("lactose intolerant", "/ˈlæktəʊs ɪnˈtɒlərənt/ — непереносимость лактозы"), ("gluten-free / dairy-free", "— без глютена / без молочного"),
                      ("may contain traces of", "/ˈtreɪsɪz/ — может содержать следы"), ("a reaction", "/riˈækʃn/ — реакция"), ("a rash · swelling · bloating", "— сыпь · отёк · вздутие"),
                      ("cross-contamination", "/ˌkrɒs kənˌtæmɪˈneɪʃn/ — перекрёстное загрязнение"), ("coeliac disease", "/ˈsiːliæk dɪˌziːz/ — целиакия")]),
       ("Recommending", ["You should definitely try …", "I’d really recommend …", "It’s a great place to …", "Make sure you book in advance.", "I wouldn’t order … – it’s quite heavy."])]
XJS = ("window.HINTS=%s;" % json.dumps(H, ensure_ascii=False) + r"""
(function(){const st=document.createElement('style');st.textContent='.tbl{border-collapse:collapse;width:100%;margin:8px 0;font-size:15.5px}.tbl th,.tbl td{border:1px solid #e3d3c6;padding:6px 10px;text-align:left;vertical-align:top}.tbl th{background:#fbeadb;color:#c4642a;font-weight:600}'
+'.dlg{background:#fbfbfd;border-left:5px solid #e8894a;padding:10px 18px;margin:8px 0}.dlg p{margin:6px 0}'
+'.focus table{border-collapse:collapse;width:100%;margin:6px 0 10px;font-size:15.5px}.focus th{background:#e8894a;color:#fff;font-weight:600;text-align:left;padding:7px 12px;width:180px;vertical-align:top;border-bottom:1px solid #fff}.focus td{background:#fbeadb;padding:7px 12px;border-bottom:1px solid #fff}'
+'.tracker{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}.tracker label{border:1.5px solid #c8c9cb;border-radius:16px;padding:3px 12px;cursor:pointer;font-size:15px}.tracker label:has(input:checked){border-color:#3a9d5d;background:#eaf7ee}';
document.head.appendChild(st);
const t=document.getElementById('trk'),n=document.getElementById('trkn');function u(){const k=t.querySelectorAll('input:checked').length;n.textContent=k+' / 6 chunks'+(k>=5?' ✓ Great!':'')}t.addEventListener('change',u);
const f=document.querySelector('[data-k=w5c]'),w=document.getElementById('wc_w5c');function c(){const v=f.value||'';const m=(v.match(/\S+/g)||[]).length;w.textContent=m+' words (50–80)'+(m>=50&&m<=80?' ✓':'')}f.addEventListener('input',c);
const o=window.afterFill;window.afterFill=()=>{if(o)o();u();c()};u();c()})();""")
SK = {"c1": "vocabulary", "f1": "grammar:Present simple", "cn": "grammar:Compound nouns", "cm": "vocabulary", "r3a": "reading", "r3b": "reading", "r3c": "vocabulary", "a4b": "vocabulary", "a4c": "vocabulary"}
h = page("1A+", "Nutrition & allergies", "LESSON · Roadmap B1+",
         "I can talk about nutrition and allergies like a coach and recommend a place to eat with 5–6 chunks.",
         LESSON, CODE, SECTIONS, K, vocab=VOC, extra_js=XJS, skills=SK)
h = h.replace("<title>1A+ Nutrition & allergies — LESSON · Roadmap B1+</title>", "<title>Anna · Roadmap B1+ 1A+ Nutrition &amp; allergies</title>").replace('href="../../../index.html"', 'href="../index.html"')
assert "<title>Anna" in h
open(os.path.join(OUT, "lessons/roadmap-1a-nutrition.html"), "w").write(h)
print("lesson", len(h), "keys", len(K))
