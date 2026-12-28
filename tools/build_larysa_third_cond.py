# -*- coding: utf-8 -*-
"""Larysa · Lesson Wed 30.12.2026 (moved from 1.01) · Third conditional (agreed 26.12: modals in the past + 3rd conditional).
Through-line continues: Mark's terrible week (28.12: what might have happened / should have) → today: If he hadn't…, he wouldn't have…
No audio (reading story), so nothing depends on AI Studio. Usage: python3 build_larysa_third_cond.py OUT_FILE [STUDENT_CODE]"""
import sys
from bp_page import page, fb, sel, inp, ta, ctl, SELF
from lar_common import e, variants, EX0, RULE, WHYBOX, TARGET, why_js
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K, HINT, WHY = {}, {}, {}
S = []
VOC = [("Third conditional", ["If + had (not) + 3rd form, … would (not) have + 3rd form", "If he hadn't gone, he wouldn't have got ill.", "might / could have = maybe"]),
       ("Story words", ["finally /ˈfaɪnəli/ — нарешті", "miss a deadline — не встигнути до терміну", "get worse — погіршитися", "none of this — нічого з цього", "give – gave – given", "come – came – come"]),
       ("New Year", ["a New Year's resolution — новорічна обіцянка собі", "look back on — озиратися назад", "I'm glad I… — я радий / рада, що…"])]

# 1 WARM-UP
S.append(("1", '<div class="bsec">Almost New Year! <span class="sub">warm-up</span></div>'
 '<p class="ins"><b class="x">1</b>Talk with your teacher. <span class="ua">Поговоріть з викладачкою — спершу все речення англійською.</span></p>'
 '<ol class="qs"><li>Are you ready for New Year? What are your plans for tomorrow night?</li><li>Looking back on 2026: what was the best thing that happened?</li><li>Do you have a New Year\'s resolution for 2027?</li></ol>'
 + ta("w1", "My notes (optional)", 60)))

# 2 QUICK REVIEW — past modals (30.12)
R2 = [("Everybody at the office is very tired this morning. They <b>___</b> gone to bed very late. (I'm sure)", "must have", "Є доказ — усі втомлені → must have."),
      ("Your friend didn't answer your message last night. She <b>___</b> been asleep. (maybe)", "might have", "Можливо → might have."),
      ("Tom says he cooked all the dishes himself. He <b>___</b> — he can't cook at all! (I'm sure he didn't)", "can't have done it", "Точно ні → can't have."),
      ("I ate too much last night. I <b>___</b> eaten the third piece of cake. (bad idea)", "shouldn't have", "Зробила, але не варто було → shouldn't have."),
      ("I didn't buy tickets for the concert, and now they're sold out. I <b>___</b> bought them in November. (good idea, but I didn't)", "should have", "Варто було, але не зробила → should have.")]
rows = ""
for i, (t, a, w) in enumerate(R2, 1):
    k = "r2_%d" % i; K[k] = [a] + (["may have", "could have"] if a == "might have" else []); HINT[k] = "Sure / maybe / sure it didn't / good idea / bad idea?"; WHY[k] = w
    opts = ["must have", "might have", "can't have done it", "should have", "shouldn't have"]
    rows += '<div class="row">%d. %s%s</div>' % (i, t.replace("<b>___</b>", sel(k, opts, 170)), fb(k))
S.append(("2", '<div class="bsec">Remember Monday? <span class="sub">must / might / can\'t / should have</span></div>'
 '<p class="ins"><b class="x">2</b>Quick review. Choose the right form. <span class="ua">Швидке повторення з понеділка.</span></p>' + rows + ctl("r2")))

# 3 STORY — reading
STORY = ("<b>Mark's terrible week</b><br>Last Sunday was a beautiful but freezing day. Ann wanted to stay at home, but Mark said, “Let's go for a walk!” "
 "They walked in the park for three hours. Mark didn't wear a hat because he forgot it in the car.<br>"
 "On Monday Mark felt chilly and had a sore throat, but he went to the office. He had an important meeting with a new client. In the meeting he coughed all the time, and he forgot the client's name. The client wasn't happy.<br>"
 "On Tuesday Mark had a high fever. He stayed in bed, so he missed the deadline for his report. His boss was angry. Three of his colleagues got the flu, too.<br>"
 "On Wednesday Mark finally called the doctor. “You've got the flu,” the doctor said. “You should have called me on Monday.”<br>"
 "Now Mark is at home, and Ann is exhausted. She says, “<b>If we hadn't gone to the park, none of this would have happened!</b>”")
T3 = [("Ann wanted to go for a walk.", "False", "Ann wanted to stay at home — it was Mark's idea."),
      ("Mark forgot his hat in the car.", "True", "Mark didn't wear a hat because he forgot it in the car."),
      ("Mark stayed at home on Monday.", "False", "He went to the office."),
      ("The client was happy after the meeting.", "False", "He forgot the client's name. The client wasn't happy."),
      ("Mark called the doctor on Monday.", "False", "He called on Wednesday — the doctor said he should have called on Monday."),
      ("Mark's colleagues got ill, too.", "True", "Three of his colleagues got the flu, too.")]
rows = ""
for i, (t, a, w) in enumerate(T3, 1):
    k = "t3_%d" % i; K[k] = [a]; HINT[k] = "Find the sentence in the story. · Знайдіть речення в історії."; WHY[k] = w
    rows += '<div class="row">%d. %s %s%s</div>' % (i, e(t), sel(k, ["True", "False"], 110), fb(k))
S.append(("3", '<div class="bsec">Mark\'s terrible week <span class="sub">reading</span></div>'
 '<p class="ins"><b class="x">3</b>Read the end of Mark\'s story. Read fast to the end first, then answer True or False. <span class="ua">Прочитайте кінець історії Марка: спершу швидко до кінця, потім True / False.</span></p>'
 '<div class="story">' + STORY + '</div>' + rows + ctl("t3")))

# 4 NOTICE — concept check + form
RULE4 = ('<p>We use the <b>third conditional</b> to imagine a <b>different past</b> — the opposite of what really happened. Often it\'s about regrets.</p>'
 '<p><b>If + had (not) + 3rd form</b>, … <b>would (not) have + 3rd form</b><br><i>If we hadn\'t gone to the park, Mark wouldn\'t have got ill.</i><br>= We went to the park. Mark got ill.</p>'
 '<p><b>might / could have</b> instead of would have = maybe: <i>If he had worn a hat, he might not have got ill.</i></p>'
 '<p>You can start with either part. With <b>if</b> first — use a comma: <i>He wouldn\'t have got ill if they hadn\'t gone to the park.</i></p>'
 '<p>Short forms: <b>\'d</b> = had (in the if-part) or would (in the other part): <i>If I\'d known, I\'d have helped.</i> Never <i>would</i> in the if-part!</p>'
 '<p class="ua">Третій тип умовних речень — уявне минуле, протилежне до того, що сталося насправді (часто — жаль). Формула: If + had + 3-тя форма, … would have + 3-тя форма. В українській: «Якби ми не пішли в парк, Марк би не захворів». У частині з if ніколи не буває would. might/could have — «можливо, … б».</p>')
C4 = [("If we hadn't gone to the park, none of this would have happened. → Did they go to the park?", "Yes", "hadn't gone = «якби не пішли» → насправді пішли. / In reality they went."),
      ("If Mark had worn a hat, he might not have got ill. → Did Mark wear a hat?", "No", "had worn = «якби вдягнув» → насправді не вдягнув. / In reality he didn't."),
      ("If he had called the doctor on Monday, he wouldn't have got worse. → Did he get worse?", "Yes", "wouldn't have got worse = «не погіршилося б» → насправді погіршилося."),
      ("In the if-part we use…", "had + 3rd form", "If + had + 3rd form (never would). / Тільки had + 3-тя форма."),
      ("In the other part we use…", "would have + 3rd form", "would / might / could + have + 3rd form.")]
rows = ""
for i, (t, a, w) in enumerate(C4, 1):
    k = "c4_%d" % i; opts = ["Yes", "No"] if i <= 3 else ["had + 3rd form", "would have + 3rd form", "past simple"]
    K[k] = [a]; HINT[k] = "Think about what REALLY happened. The sentence says the opposite. · Подумайте, що сталося насправді."; WHY[k] = w
    rows += '<div class="row">%d. %s %s%s</div>' % (i, e(t), sel(k, opts, 200), fb(k))
S.append(("4", '<div class="bsec">How does it work? <span class="sub">If he hadn\'t…, he wouldn\'t have…</span></div>'
 '<p class="ins"><b class="x">4</b>Answer the questions. What really happened? <span class="ua">Що сталося насправді? Речення з if говорить протилежне.</span></p>' + rows + ctl("c4")
 + RULE("third conditional", RULE4)))

# 5 BUILD THE CHAIN
B5 = [("Mark forgot his hat. → His head got cold.", "If / Mark / not forget / his hat → his head / not get / cold", "If Mark hadn't forgotten his hat, his head wouldn't have got cold."),
      ("He went to the office. → He gave the flu to his colleagues.", "If / he / not go / to the office → he / not give / the flu to his colleagues", "If he hadn't gone to the office, he wouldn't have given the flu to his colleagues."),
      ("He coughed all the time. → He forgot the client's name.", "If / he / not cough / all the time → he / not forget / the client's name", "If he hadn't coughed all the time, he wouldn't have forgotten the client's name."),
      ("He didn't call the doctor on Monday. → He got worse.", "If / he / call / the doctor on Monday → he / not get / worse", "If he had called the doctor on Monday, he wouldn't have got worse."),
      ("He didn't wear a hat. → Maybe that's why he got ill.", "If / he / wear / a hat → he / might not / get / ill", "If he had worn a hat, he might not have got ill."),
      ("They didn't take a taxi home. → They were very cold.", "If / they / take / a taxi home → they / not be / so cold", "If they had taken a taxi home, they wouldn't have been so cold.")]
rows = EX0('Ann didn\'t stay at home. → She got cold too. <span class="cue">(If / Ann / stay / at home → she / not get / cold)</span><br>→ <b>If Ann had stayed at home, she wouldn\'t have got cold.</b>')
for i, (fact, cue, a) in enumerate(B5, 1):
    k = "b5_%d" % i; K[k] = variants(a) + variants(a.replace("got", "gotten")); HINT[k] = "If + had (not) + 3rd form, … would (not) have + 3rd form. Is the fact positive or negative? · Факт був «так» — у реченні «not», і навпаки."; WHY[k] = a
    if i == 4: rows += '<p class="hint">⬇️ Now the fact is negative (he didn\'t…), so the if-part is positive: <b>If he had called…</b></p>'
    rows += '<div class="row">%d. %s <span class="cue">(%s)</span><br>%s%s</div>' % (i, e(fact), e(cue), inp(k, 560, "If …, … would(n't) have …"), fb(k))
V3T = ('<details class="rulebox"><summary>📗 3rd forms for this step</summary><div class="v3">' + "".join('<span><b>%s</b> – %s – <b class="v">%s</b></span>' % v for v in
       [("forget", "forgot", "forgotten"), ("get", "got", "got"), ("go", "went", "gone"), ("give", "gave", "given"), ("cough", "coughed", "coughed"), ("call", "called", "called"),
        ("wear", "wore", "worn"), ("take", "took", "taken"), ("be", "was / were", "been"), ("know", "knew", "known"), ("come", "came", "come"), ("have", "had", "had")]) + '</div></details>')
S.append(("5", '<div class="bsec">The chain <span class="sub">one thing leads to another</span></div>'
 '<p class="ins"><b class="x">5</b>Imagine a different week for Mark. Write the whole sentence. Say it aloud first. <span class="ua">Уявіть інший тиждень Марка. Спершу скажіть уголос, потім напишіть усе речення.</span></p>'
 + V3T + rows + ctl("b5")))

# 6 MISTAKE CLINIC
E6 = [("If he would have called the doctor, he wouldn't have got worse.", ["If he had called the doctor, he wouldn't have got worse."], "У частині з if — had, ніколи would.", "In the if-part we use had, never would."),
      ("If I had know, I would have helped you.", ["If I had known, I would have helped you."], "Після had — 3-тя форма: know – knew – known.", "After had we need the 3rd form: known."),
      ("If she hadn't been ill, she would came.", ["If she hadn't been ill, she would have come."], "Друга частина: would have + 3-тя форма (come – came – come).", "The other part is would have + 3rd form."),
      ("If we didn't go to the park, he wouldn't have got ill.", ["If we hadn't gone to the park, he wouldn't have got ill."], "Уявне минуле: hadn't + 3-тя форма, не past simple.", "For an imaginary past we use hadn't + 3rd form, not past simple."),
      ("I would have call you, but my phone was dead.", ["I would have called you, but my phone was dead."], "Після would have — 3-тя форма: called.", "After would have we need the 3rd form: called."),
      ("If I had more time last year, I would have learned Italian.", ["If I had had more time last year, I would have learned Italian."], "had (основне дієслово) у 3-й формі теж had → had had.", "The 3rd form of have is had, so: If I had had…")]
rows = ""
for i, (w, acc, ua, en) in enumerate(E6, 1):
    k = "e6_%d" % i; K[k] = [v for a in acc for v in variants(a)]; HINT[k] = "Open «Чому? · Why?» next to the sentence."; WHY[k] = acc[0]
    rows += '<div class="row">%d. <s class="wrongs">%s</s> %s<br>%s%s</div>' % (i, e(w), WHYBOX(ua, en), inp(k, 560, "Write the correct sentence"), fb(k))
S.append(("6", '<div class="bsec">Mistake clinic</div>'
 '<p class="ins"><b class="x">6</b>Correct the mistakes. <span class="ua">Виправте помилки. Біля кожної — пояснення українською та англійською.</span></p>' + rows + ctl("e6")))

# 7 REAL LIFE — work and her year
W7 = [("The government cancelled the old rules before the new rules were ready. Your clients call you every day.", "If the government had adopted the new rules earlier, my clients wouldn't have called me every day."),
      ("Last week the internet didn't work during our lesson, and we didn't finish the listening.", "If the internet had worked, we would have finished the listening."),
      ("Something good that happened to you in 2026 because of something you did.", "If I hadn't done the professional course, I wouldn't have understood the new rules so well.")]
rows = ""
for i, (sit, model) in enumerate(W7, 1):
    rows += ('<div class="row">%d. %s<br>%s<details class="model"><summary>Compare with a model answer</summary><i>%s</i><br><small>Your answer can be different. Check: <b>If + had + 3rd form</b>, … <b>would have + 3rd form</b>?</small></details></div>'
             % (i, e(sit), ta("w7_%d" % i, "If …, … would(n't) have …", 50), e(model)))
S.append(("7", '<div class="bsec">Real life <span class="sub">work and your year</span></div>'
 '<p class="ins"><b class="x">7</b>Make a third conditional sentence about each situation. Say it, then write it. <span class="ua">Складіть речення третього типу про кожну ситуацію: скажіть, потім запишіть.</span></p>' + rows))

# 8 SPEAKING
S.append(("8", '<div class="bsec">★ Speaking <span class="sub">Sliding doors · 2026</span></div>'
 + TARGET("the third conditional (<i>If I hadn\'t…, I wouldn\'t have…</i>) together with <i>should have / might have</i> from Monday.",
          "we use it to talk about regrets, lucky moments and the reasons for problems — with friends, in the family and with clients (“If you had sent the documents on time, …”).",
          "you can look back on the year and explain how one thing led to another, in English, in long sentences.",
          "I can imagine a different past with If + had + 3rd form · I can say what would or might have happened · I can tell a short chain story.")
 + '<p class="ins"><b class="x">8A</b>Chain game. Your teacher starts, you continue the chain — at least 4 links. <span class="ua">Ланцюжок: викладачка починає, ви продовжуєте — щонайменше 4 ланки.</span></p>'
 '<div class="card">If I hadn\'t woken up late, I wouldn\'t have missed the bus. → If I hadn\'t missed the bus, … → If …</div>'
 + ta("c8", "If I hadn't missed the bus, I wouldn't have…", 70)
 + '<p class="ins"><b class="x">8B</b>Your 2026. Tell your teacher about three moments: ① a lucky moment (<i>If I hadn\'t…, I wouldn\'t have…</i>) ② a regret (<i>If I had…, I would have…</i>) ③ a guess (<i>If…, I might have…</i>). Speak for about 1 minute. '
 '<span class="ua">Ваш 2026: щасливий момент, жаль і припущення. Говоріть ≈1 хвилину.</span></p>'
 + ta("y8", "If I hadn't…, I wouldn't have… · If I had…, I would have… · If…, I might have…", 80)
 + '<div style="margin-top:20px">%s</div>' % (SELF % "Я можу уявити інше минуле: If + had + 3-тя форма, … would / might have + 3-тя форма. Наскільки впевнено?")))

SK = {"r2": "grammar:Modals in the past", "t3": "reading", "c4": "grammar:Third conditional", "b5": "grammar:Third conditional", "e6": "grammar:Third conditional"}
html = page("30.12", "If he hadn't gone…", "LESSON", "Я можу уявити інше минуле й пояснити, що сталося б інакше: If + had + 3-тя форма, … would / might have + 3-тя форма.",
            "Larysa · Third conditional · Lesson 30.12", CODE, S, K, VOC, acc="#3fa9ad", acc2="#e6f4f4", dark="#2b8185", grad2="#5cc1c4", footer="", extra_js=why_js(WHY, HINT), skills=SK)
open(OUT, "w").write(html); print("ok", OUT, len(K), "keys")
