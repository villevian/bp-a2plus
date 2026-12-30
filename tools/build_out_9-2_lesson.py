# -*- coding: utf-8 -*-
"""Outcomes Pre-Intermediate (2nd ed.) · 9.2 The power of the mind (SB pp. 82–83) — student lesson page, Larysa 26.12.2026.
Book lesson typed out (no book screenshots, Vale 28.12), instructions for a 1:1 lesson with Ukrainian help. TB: teacher/outcomes-9-2.html
Usage: python3 build_out_9-2_lesson.py OUT_FILE [STUDENT_CODE]"""
import sys, json, html as H
from bp_page import page, fb, inp, ta, ctl, radios, SELF
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K, HINT, WHY = {}, {}, {}
e = lambda s: H.escape(s, quote=True)
IMG = "img/"
INS = lambda n, en, ua: '<p class="ins"><b class="x">%s</b>%s <span class="ua">%s</span></p>' % (n, en, ua)
ANS = '<p class="ans">✏️ Your answers ↓</p>'
VOC = [("Health and the mind", ["healthcare /ˈhelθkeə/", "health insurance /ˈhelθ ɪnˌʃʊərəns/", "taxes /ˈtæksɪz/", "a placebo /pləˈsiːbəʊ/", "a nocebo /nəʊˈsiːbəʊ/", "hypnotherapy /ˌhɪpnəʊˈθerəpi/", "meditation /ˌmedɪˈteɪʃn/", "side effects /ˈsaɪd ɪˌfekts/", "blood pressure /ˈblʌd ˌpreʃə/"]),
       ("Word forms (Ex 4)", ["different → a difference /ˈdɪfrəns/", "treatment → treat /triːt/", "science → a scientist /ˈsaɪəntɪst/", "experience (v) → experience (n)", "emotions → emotional /ɪˈməʊʃənl/", "operate → an operation /ˌɒpəˈreɪʃn/", "recovery → recover /rɪˈkʌvə/", "injured → an injury /ˈɪndʒəri/"]),
       ("mind /maɪnd/ and matter /ˈmætə/", ["It's just a question of mind over matter.", "What's the matter?", "I don't mind.", "It doesn't matter.", "Never mind.", "To make matters worse…", "You don't mind? / Would you mind?", "I've got a lot on my mind.", "That's a matter of opinion."])]
ART_INTRO = "In many countries, the cost of healthcare is increasing, but people don’t want to pay extra taxes to pay for it. Perhaps because of this, interest is growing in how the power of the mind can help us stay fit, prevent illness and even treat ourselves when we are ill. Here are six ways that mind power could make a difference."
ART = [("PLACEBOS", "If you give asthma sufferers ‘medicine’ and tell them it will help their condition, many of them will report that they feel better after taking it, even when that ‘medicine’ wasn’t actually real – it was a placebo. Sometimes doctors can measure physical changes after patients take a placebo. For example, their blood pressure may fall. So it seems the placebo effect is not just a trick of the mind."),
 ("NOCEBOS", "The nocebo effect is a kind of opposite of the placebo effect. You get an illness because you believe you will. When doctors give a patient a drug to treat a serious illness, they tell them about problems (or side effects) that the drug might cause, like a headache or a rash. Experiments show that a percentage of people get these side effects even when the drug they receive is just a sugar pill."),
 ("MEDITATION", "Scientists have studied monks who have learned to control their bodies by meditating. In one experiment, a monk sat in a cold room with a wet sheet over his shoulders. Most people would get very very cold, but the monk concentrated and increased his body temperature to 40°C. He actually dried the sheet!"),
 ("THE PAIN’S NOT SO BAD", "Scientists have shown that when some people experience pain, for example in a marathon or at the dentist’s, they deal with it better for two reasons. Firstly, they prepare themselves beforehand – they imagine the pain. Secondly, when they feel the pain, their reaction is less emotional: they think ‘Oh I notice there’s a pain in my tooth’, rather than ‘Ahhh! That hurts so badly! Help me!’ The psychologist Dr Martin Paulus has also shown that people can learn how to do this with training."),
 ("HYPNOTHERAPY", "In 2014, the singer Alama Kante had a successful operation on her throat in France. She was hypnotised before it, so she did not need any drugs and she could sing during the operation. This way her voice was not damaged and she recovered more quickly. Hypnotherapy has also been successful in other areas, such as helping people give up smoking."),
 ("DON’T GIVE UP", "There is a quote that ‘age is a question of mind over matter. If you don’t mind, it doesn’t matter!’ In the past, many people stopped playing sport, not because of injury, but because they <i>thought</i> they were too old. However, science is discovering that our bodies can work well into old age, if we don’t stop practising. Like Fauja Singh: he ran his first marathon when he was 89 and continued to run after he was 100!")]
ARTH = '<div class="art"><h2>MIND OVER MATTER</h2><p class="lead">%s</p><div class="cols">%s</div></div>' % (ART_INTRO, "".join('<div class="ap"><h3>%s</h3><p>%s</p></div>' % (h, t) for h, t in ART))
S = []
# 1
S.append(("1", '<div class="bsec">Reading · The power of the mind</div>'
 + INS("1", "Read the introduction to the article. Then discuss these questions with your teacher.", "Прочитайте вступ до статті. Потім обговоріть питання з учителькою.")
 + '<div class="art"><h2>MIND OVER MATTER</h2><p class="lead">%s</p></div>' % ART_INTRO + ANS
 + "".join('<p class="ins">%s</p>%s' % (q, ta("r1_%d" % i, "", 40)) for i, q in enumerate([
   "• In your country, is healthcare paid through tax or do people have private health insurance?",
   "• Is the cost of healthcare a problem in your country? Why? / Why not?",
   "• Why do you think the cost of healthcare is increasing in some countries?",
   "• How can the power of the mind help good health?",
   "• Have you heard of any of the following? Say what you know about them: hypnotherapy, meditation, nocebos, placebos."], 1))))
# 2
TOP = ["emotional reactions", "exercise in old age", "hypnotherapy", "meditation", "nocebos", "placebos"]
S.append(("2", '<div class="bsec">Read the article</div>' + INS("2", "Read the rest of the article. Find out how the following can affect health.", "Прочитайте решту статті. Знайдіть, як кожна з цих речей може впливати на здоров\'я.")
 + '<div class="card" style="font-size:17px">emotional reactions · exercise in old age · hypnotherapy · meditation · nocebos · placebos</div>'
 + '<div class="card">📖 <b>How to read:</b> ① Read the 6 headings first. ② Read fast to the end — don\'t stop for new words. ③ Read again and write one short note for each topic.</div>'
 + ARTH + ANS
 + "".join('<div class="row"><b>%s:</b> %s</div>' % (e(t), ta("r2_%d" % i, "It can… / They…", 36)) for i, t in enumerate(TOP, 1))))
# 3
A3 = ["No", "Yes", "No", "Yes", "No", "Yes", "Yes", "No"]
W3 = ["No — the placebo effect can help, but that doesn't mean drugs are never needed.", "Yes — doctors can measure physical changes, e.g. blood pressure may fall.",
      "No — only some side effects.", "Yes — the monk increased his body temperature to 40°C.", "No — people can learn to deal with pain with training.",
      "Yes — Alama Kante didn't need drugs and recovered more quickly.", "Yes — people stop because they think they are too old.", "No — the article doesn't say this."]
rows = ""
S3 = ["Asthma sufferers don't need drugs.", "With a placebo, there can be changes in the body.", "All side effects of drugs are caused by the nocebo effect.",
      "Some people can change their body temperature by thinking about it.", "How well you deal with pain depends completely on your character.",
      "Using hypnotherapy instead of drugs can mean operations are more successful.", "You are as old as you feel.", "As you get older, you are more likely to get injured playing sport."]
for i, (a, w) in enumerate(zip(A3, W3), 1):
    k = "a3_%d" % i; K[k] = [a]; HINT[k] = "Знайдіть потрібний абзац і перечитайте його."; WHY[k] = w
    rows += '<div class="row"><b>%d</b> %s<br>%s%s</div>' % (i, e(S3[i - 1]), radios(k, [("Yes", "Yes, the writer says this"), ("No", "No")]), fb(k))
S.append(("3", '<div class="bsec">Is it the writer\'s argument?</div>' + INS("3", "Read each sentence and decide whether it is an argument the writer makes.", "Прочитайте кожне речення і вирішіть: автор статті справді так каже?") + ANS + rows + ctl("a3", "chkRad")))
# 4
A4 = [("see a big ___", ["difference"]), ("___ cancer", ["treat"]), ("become a ___", ["scientist"]), ("no previous ___", ["experience"]),
      ("give ___ support", ["emotional"]), ("the ___ went well", ["operation"]), ("___ from the flu", ["recover"]), ("a bad knee ___", ["injury"])]
H4 = ["different → іменник", "treatment → дієслово", "science → людина", "experience → іменник", "emotions → прикметник", "operate → іменник", "recovery → дієслово", "injured → іменник"]
rows = ""
L4 = ["several <b>different</b> solutions", "provide <b>treatment</b> for free", "study <b>science</b>", "<b>experience</b> difficulties", "control my <b>emotions</b>", "<b>operate</b> on his leg", "make a good <b>recovery</b>", "get <b>injured</b> playing football"]
for i, ((t, acc), h) in enumerate(zip(A4, H4), 1):
    k = "w4_%d" % i; K[k] = acc; HINT[k] = h + ". Знайдіть слово в статті."; WHY[k] = t.replace("___", acc[0])
    a, b = t.split("___"); rows += '<div class="row">%d <span class="l4">%s</span> → %s%s%s%s</div>' % (i, L4[i - 1], e(a), inp(k, 140, "…"), e(b), fb(k))
S.append(("4", '<div class="bsec">Word forms</div>' + INS("4", "Complete the second phrase with the correct form of the word in <b>bold</b>. All the missing words are in the article.", "Допишіть друге словосполучення: потрібна інша форма слова, виділеного жирним. Усі слова є в статті.") + ANS + rows + ctl("w4")))
# 5
S.append(("5", '<div class="bsec">Discuss</div>' + INS("5", "Discuss the following with your teacher.", "Обговоріть з учителькою.") + ANS
 + '<p class="ins">• Give other examples of some of the six suggestions in the article. Think about your own experience, knowledge, people you know or stories in the news.</p>' + ta("d5_1", "", 50)
 + '<p class="ins">• Say how each of the six suggestions could reduce the cost of healthcare.</p>' + ta("d5_2", "", 50)))
# 6
A6 = [("It's just a question of mind over ___", ["matter"]), ("What's the ___?", ["matter"]), ("I don't ___", ["mind"]), ("It doesn't ___", ["matter"]),
      ("Never ___", ["mind"]), ("To make ___s worse", ["matter"]), ("You don't ___?", ["mind"]), ("Would you ___?", ["mind"]), ("I've got a lot on my ___", ["mind"]), ("That's a ___ of opinion", ["matter"])]
rows = ""
E6 = ["to explain that you can do something very difficult or horrible by concentrating and using your thoughts.", "if you think someone looks worried or ill and you want to know the reason.",
      "when you are happy with all the choices and want someone else to decide.", "when what you said or did is not important and you don't want to continue to talk about it.",
      "when you are telling someone not to worry or be sad.", "when you're telling a story about a problem and want to say something caused extra problems.",
      "", "to check that someone is sure they are happy to do something.", "to say you have problems you are worrying about.", "when you disagree with what someone said."]
for i, (t, acc) in enumerate(A6, 1):
    n = i if i < 8 else i - 1
    k = "m6_%d" % i; K[k] = acc; HINT[k] = "mind — про думки, «я не проти»; matter — «проблема», «важливо»."; WHY[k] = t.replace("___", acc[0])
    a, b = t.split("___"); rows += '<div class="row">%s <i>%s%s%s</i>%s%s</div>' % (n if i != 8 else "&nbsp;&nbsp;", e(a), inp(k, 110, "mind / matter"), e(b), (' <span class="e6">— %s</span>' % e(E6[i - 1])) if E6[i - 1] else "", fb(k))
S.append(("6", '<div class="bsec">Phrases with mind and matter</div>'
 + '<div class="card"><b>Phrases with <i>mind</i> and <i>matter</i></b><br>In the article, you saw the quote: <i>‘Age is a question of <b>mind over matter</b>. If <b>you don’t mind</b>, <b>it doesn’t matter</b>!’</i><br>Some words like <i>mind</i> and <i>matter</i> are mainly used as part of fixed phrases. You need to learn the phrases rather than just the single words.'
 + '<br><span class="ua">mind — «думка; я не проти» · matter — «проблема; важливо». Вчимо цілі фрази, а не окремі слова.</span></div>'
 + INS("6", "Complete the sentences with <i>mind</i> or <i>matter</i>.", "Допишіть mind або matter. Пояснення після фрази каже, коли ми так говоримо.") + ANS + rows + ctl("m6")))
# 7
S.append(("7", '<div class="bsec">Pronunciation</div>' + INS("7", "🎧 Listen and notice which sounds are stressed. Then listen again and repeat.", "Послухайте і зверніть увагу, які звуки наголошені. Потім послухайте ще раз і повторюйте.")
 + '<div class="card">🎧 <b>How to listen:</b> ① Listen to all 9 phrases without stopping. Which words sound strong? ② Listen again — pause after each phrase and repeat it 2 times, with the same stress and tune.</div>'
 + '<audio controls preload="none" src="../audio/track54.mp3" style="width:100%;margin:8px 0"></audio>'
 + '<details class="ascr"><summary>📄 Audio script — open after you listen · Скрипт аудіо (відкрийте після прослуховування)</summary><ol style="margin:6px 0">%s</ol></details>' % "".join("<li>%s</li>" % x for x in ["It's just a question of mind over matter.", "What's the matter?", "I don't mind.", "It doesn't matter.", "Never mind.", "To make matters worse …", "You don't mind?", "I've got a lot on my mind.", "That's a matter of opinion."])
 + '<p class="ins">Write the stressed words you hear (one phrase or more):</p>' + ta("p7", "mind… matter…", 40)))
# 8
A8 = [("1 A: So I was already late and then ___, the bus broke down.", ["to make matters worse"]), ("B: Well, ___. At least you're here now.", ["never mind"]),
      ("2 B: Sorry. ___ at the moment.", ["I've got a lot on my mind", "i have got a lot on my mind"]), ("3 B: ___.", ["I don't mind"]),
      ("4 B: Well, ___. I pay enough in taxes already!", ["that's a matter of opinion", "that is a matter of opinion"]), ("5 A: ___?", ["What's the matter", "what is the matter"]),
      ("B: ___? — A: No, of course not.", ["You don't mind", "Would you mind"])]
C8 = {3: "2 A: How could you make such a silly mistake?", 4: "3 A: What do you want to eat tonight?", 5: "4 A: They don't spend enough on healthcare.",
      7: "B: Oh, nothing really. I just have a bit of a headache.<br>A: Shall I go to the shop and get some aspirin?"}
A8[2] = ("B: Sorry. ___ at the moment.", A8[2][1]); A8[3] = ("B: ___.", A8[3][1]); A8[4] = ("B: Well, ___. I pay enough in taxes already!", A8[4][1])
rows = ""
for i, (t, acc) in enumerate(A8, 1):
    if i in C8: rows += '<div class="row d8c">%s</div>' % C8[i]
    k = "d8_%d" % i; K[k] = acc; HINT[k] = "Оберіть фразу з вправи 6, яка підходить за змістом."; WHY[k] = acc[0]
    a, b = t.split("___"); rows += '<div class="row">%s%s%s%s</div>' % (e(a), inp(k, 250, "phrase from Ex 6"), e(b), fb(k))
S.append(("8", '<div class="bsec">Short dialogues</div>' + INS("8", "Complete these short dialogues with phrases from Exercise 6.", "Допишіть діалоги фразами з вправи 6.") + ANS + rows + ctl("d8")
 + '<div class="card">🗣 Now read each dialogue aloud with your teacher — then change roles. <span class="ua">Прочитайте діалоги вголос з учителькою, потім поміняйтеся ролями.</span></div>'))
S.append(("9", '<div class="bsec">Speaking · Mind over matter</div>'
 + INS("9", "Role-play with your teacher. Choose a card. Your teacher starts, you answer with a phrase with <i>mind</i> or <i>matter</i> and keep the conversation going (4–6 lines). Then change roles.", "Рольова гра з учителькою: оберіть картку, відповідайте фразою з mind або matter і продовжуйте розмову 4–6 реплік. Потім міняємося ролями.")
 + '<div class="cards9">%s</div>' % "".join('<div class="c9"><b>%s</b><br>%s</div>' % (t, d) for t, d in [
   ("☕ At a café", "Your friend asks: <i>Tea or coffee? Here or by the window?</i>"),
   ("😟 A worried friend", "Your friend looks tired and quiet today. Ask what is wrong and help."),
   ("🚌 A terrible morning", "Tell your friend about a bad morning: one problem, then a bigger problem."),
   ("🏥 Healthcare", "Your friend says: <i>Doctors should give everybody placebos — it's cheaper!</i> You don't agree."),
   ("🧓 Never too old", "Your aunt (70) wants to start running. Your cousin says she is too old. What do you say?")])
 + '<div class="card">💬 <i>What\'s the matter? · Never mind. · It doesn\'t matter. · I don\'t mind. · Would you mind…? · To make matters worse… · I\'ve got a lot on my mind. · That\'s a matter of opinion. · It\'s just a question of mind over matter.</i></div>'
 + ta("s9", "Write one of your dialogues here after you speak (optional).", 60)
 + '<div style="margin-top:20px">%s</div>' % (SELF % "Я розумію статтю про силу думки й можу вживати фрази з mind і matter у коротких діалогах. Наскільки впевнено?")))

JS = r"""document.head.insertAdjacentHTML("beforeend",`<style>.bkw{margin:8px 0}.bk{width:100%;max-width:640px;display:block;border:1px solid #e6e6e6;border-radius:8px}
.hero{width:100%;border-radius:10px;margin:0 0 10px}.ans{font-weight:600;color:#2b8185;margin:10px 0 4px}.card{background:#effafa;border:1.5px dashed #3fa9ad;border-radius:8px;padding:10px 14px;margin:12px 0}
.art{background:#eef8fb;border-radius:10px;padding:14px 18px;margin:10px 0}.art h2{font-size:30px;margin:0 0 8px;color:#2b8185;letter-spacing:1px}.art .lead{color:#5b3f8c;font-size:17px;margin:0 0 10px}.art .cols{columns:2 300px;column-gap:28px}.ap{break-inside:avoid;margin:0 0 12px}.ap h3{margin:0 0 4px;font-size:16px;letter-spacing:.5px}.ap p{margin:0;font-size:16.5px;line-height:1.6;font-family:Georgia,serif}
.ins .ua{display:block;font-weight:400;color:#5f6062;font-size:15px;margin-top:3px}.card .ua{display:block;color:#5f6062;font-size:15px;margin-top:4px}.l4{display:inline-block;min-width:230px}.e6{color:#5f6062;font-size:15px}
details.ascr{margin:8px 0;border:1.5px solid #3fa9ad;border-radius:8px;padding:6px 12px;background:#f7fcfc}details.ascr summary{cursor:pointer;font-weight:600;color:#2b8185;min-height:36px;padding:4px 0}
.cards9{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:10px;margin:10px 0}.c9{border:1.5px solid #3fa9ad;border-radius:10px;padding:10px 12px;background:#fff;font-size:16px;line-height:1.5}
.d8c{margin-top:14px;color:#333}.row label.opt{display:inline-block;margin:4px 10px 4px 0;padding:8px 12px;min-height:40px}textarea.g{overflow:hidden;resize:vertical}</style>`);
const HINT=__HINT__;const WHY=__WHY__;
function fbk(k,ok){const f=$("fb_"+k);if(!f)return;f.className="fb show "+(ok?"ok":"no");f.querySelector(".h").innerHTML=ok?"✓ "+(WHY[k]||""):"✗ "+(HINT[k]||"Спробуйте ще раз.")}
function grow(t){t.style.height="auto";t.style.height=Math.max(t.scrollHeight+2,44)+"px"}
document.addEventListener("input",e=>{if(e.target.tagName==="TEXTAREA")grow(e.target)});window.afterFill=()=>{document.querySelectorAll("textarea.g").forEach(grow)};
""".replace("__HINT__", json.dumps(HINT, ensure_ascii=False)).replace("__WHY__", json.dumps(WHY, ensure_ascii=False))
SK = {"a3": "reading", "w4": "vocabulary", "m6": "vocabulary", "d8": "vocabulary"}
html = page("9.2", "The power of the mind", "LESSON", "Я розумію статтю про те, як думки впливають на здоров'я, і вживаю фрази з mind і matter у коротких діалогах.",
            "Outcomes Pre-int 9.2 The power of the mind", CODE, S, K, VOC, acc="#3fa9ad", acc2="#e6f4f4", dark="#2b8185", grad2="#5cc1c4", footer="", extra_js=JS, skills=SK)
html = html.replace('<details class="voc" open>', '<details class="voc">', 1)  # closed: the box lists the answers to Ex 4 and 6
open(OUT, "w").write(html); print("ok", OUT)
