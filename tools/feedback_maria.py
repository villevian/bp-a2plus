LV = ["A1", "A1+", "A2", "A2+", "B1", "B1+", "B2"]

GOAL = {"level": 3, "label": "A2+ next"}

# What we work on until it becomes automatic (shown on every feedback page; a lesson can override with "focus")
U = lambda t: '<span class="ua">%s</span>' % t

FOCUS = [
 ("1. am / is / are in every sentence", "<i>It’s very positive. It’s very hard. The drivers are crazy.</i> Not <i>it very positive</i>. " + U("без is речення не працює")),
 ("2. can / should / recommend + verb", "<i>I can train. You should go. You shouldn’t go there.</i> Not <i>I can training</i>."),
 ("3. Present perfect for experience", "<i>Have you been to Miami? Yes, I have. I’ve been there twice. My day has just started.</i> " + U("досвід у житті, без точного часу"))]

LESSONS = [{
 "date": "2026-12-15", "datehuman": "15 December 2026",
 "title": "Have you ever been there? Places to visit",
 "points": ["Present perfect, past simple, past perfect", "Running a race: good or bad experience?", "it hurts, ache, pain; proud of; do your best", "Recommending: You should! Don’t!", "Places: Jacksonville, St. Augustine, Miami"],
 "lead": "A lesson about experiences and places. You talked about a picture of a race and gave real reasons in English: <i>Because it’s very hard. It’s very emotional.</i> Then you named good places in your area: Downtown Jacksonville, St. Augustine, Miami. The main thing to practise now: <i>is / are</i> in every sentence, and the verb after <i>can</i>.",
 "level": {"overall": 1.4, "label": "A1+",
   "skills": [("Speaking · accuracy", 1.0, "A1+"), ("Speaking · fluency", 1.3, "A1+"), ("Listening", 2.0, "A2"), ("Vocabulary", 1.7, "A2"), ("Grammar", 1.0, "A1+"), ("Pronunciation", 1.5, "A1+")],
   "note": "Starting point on this page. AI estimate from the lesson recording (CEFR descriptors), checked by your teacher. You understand much more than you can say yet, and that is normal at this level. Speaking grows fast with practice."},
 "speed": {"wpm": 45, "fillers": "—", "fillgoal": 8, "real": 45, "share": 25,
   "note": "First measurement, approximate. Short answers and single words, with long thinking pauses.",
   "tip": "<b>A good start.</b> Try to finish the sentence in English, even with a mistake: <i>It is very hard, but it is very positive.</i> If you don’t know a word, ask: <i>How do you say …?</i> " + U("Як сказати …?")},
 "better": [
   "<b>You correct yourself:</b> <i>I take… I took.</i> You heard that the story was in the past and changed the verb.",
   "<b>You repeat new phrases at once:</b> <i>Do your best. You can be proud.</i>",
   "<b>You try the new grammar:</b> <i>My day just start… starting.</i> Almost there: <i>My day has just started.</i>",
   "<b>You give reasons:</b> <i>Because it’s very hard.</i>"],
 "well": [
   "<b>A past sentence, correct:</b> <i>When I started, it was difficult for me.</i>",
   "<b>Your opinion:</b> <i>I think it’s interesting. I think it’s good. It’s nice.</i>",
   "<b>Good adjectives:</b> <i>It’s very emotional. And sometimes very hard. It’s individual.</i>",
   "<b>A good idea in a few words:</b> <i>You travel and see a beautiful place.</i>",
   "<b>Your places:</b> a mall, a park, a coffee house, Downtown Jacksonville, St. Augustine (<i>small city</i>), Miami. Real places for real conversations."],
 "did": [
   "<b>Small talk:</b> how your day is going, and how hard it is to leave your comfort zone in a new language.",
   "<b>Grammar:</b> present perfect, past simple and past perfect: <i>I’ve been there twice. I did my homework. When he came, I had already cooked everything.</i>",
   "<b>Picture:</b> people running a race. Is it a good or a bad experience? Why?",
   "<b>New words:</b> <i>do your best, be proud of, it hurts, ache, pain, it has to do with, fake it till you make it</i>.",
   "<b>9A:</b> tourists in Istanbul: <i>Have you been to …? Have you tried the fish here?</i>",
   "<b>Recommending:</b> <i>You should! Don’t! You shouldn’t. You mustn’t.</i>",
   "<b>Your places:</b> a list of places in your city, four good places to visit and why."],
 "errors": [
   ("1. No is / are " + U("найважливіше: без is речення не працює"), "after race it very positive", "After the race, it’s very positive."),
   ("2. Present perfect " + U("щойно = has just + 3 форма"), "My day just start.", "My day has just started."),
   ("3. can + verb " + U("після can — дієслово без -ing"), "I can training", "I can train."),
   ("4. Wrong word " + U("«максимум» англійською = do your best"), "You can visit maximum.", "You can do your best."),
   ("5. Language names " + U("мова = Ukrainian, країна = Ukraine"), "language Ukraine · Ukraine language", "Ukrainian · the Ukrainian language"),
   ("6. many / a lot of " + U("very не ставимо перед more / much people"), "very more · very much people", "many more · a lot of people"),
   ("7. There are " + U("багато чогось у місці = there are"), "It’s very crazy driver.", "There are crazy drivers there. / The drivers are crazy."),
   ("8. be + -ing " + U("-ing тільки з am / is / are"), "because you running", "because you are running / when you run"),
   ("9. not a " + U("заперечення з is: it’s not a …"), "No good idea.", "It’s not a good idea.")],
 "checktip": "Before you finish a sentence, check: is there a verb? <i>It <b>is</b> very hard. The drivers <b>are</b> crazy.</i>",
 "rules": [
   ("1. am / is / are", "<ul><li>Adjective after it → <b>is</b>: <i>It’s very hard. It’s very emotional. It’s nice.</i></li><li>Many people or things → <b>are</b>: <i>The drivers are crazy. The views are beautiful.</i></li><li>Many things in a place → <b>there are</b>: <i>There are crazy drivers in Miami.</i> " + U("там є") + "</li></ul>"),
   ("2. Three times of the past", "<div class='tbl'><table><tr><th>Form</th><th>When</th><th>Example</th></tr><tr><td><b>Present perfect</b><br>have / has + been, tried, done</td><td>experience in life, no exact time; past + now</td><td><i>Have you been to Paris? I’ve been there twice. My day has just started.</i></td></tr><tr><td><b>Past simple</b></td><td>finished time: yesterday, in 2022, when I started</td><td><i>I did my homework yesterday. When I started, it was difficult.</i></td></tr><tr><td><b>Past perfect</b><br>had + done</td><td>one past action before another past action</td><td><i>When he came, I had already cooked everything.</i></td></tr></table></div>"),
   ("3. Have you been to …?", "<ul><li><i>Have you been to Miami?</i> <b>Yes, I have. / Yes, once. / Yes, a few times.</b></li><li><b>No, I haven’t. / No, never.</b></li><li><i>Have you ever tried the fish here?</i> " + U("ever = колись") + "</li></ul>"),
   ("4. can / should / must + verb", "<p><b>can, should, shouldn’t, must, mustn’t + verb</b> (no <i>to</i>, no <i>-ing</i>): <i>I can train. You should go. You mustn’t drive fast.</i><br><b>recommend</b>: <i>I recommend this café. I don’t recommend going there at night.</i></p>"),
   ("5. Recommending", "<ul><li><b>You should!</b> = it’s good, go: <i>Have you been to St. Augustine? No, I haven’t. Oh, you should! It’s really beautiful.</i></li><li><b>Don’t!</b> = it’s bad: <i>Don’t! It’s very expensive.</i></li><li><b>You shouldn’t</b> = I don’t recommend. <b>You mustn’t</b> = a strong rule, it’s not allowed. " + U("не можна")+ "</li><li>Always say <b>why</b>.</li></ul>"),
   ("6. Words for pain (general)", "<ul><li><b>It hurts.</b> " + U("болить") + "</li><li><b>My legs ache</b> after running. " + U("ниють") + "</li><li><b>a sharp pain</b> = гострий біль · <b>back pain</b> = біль у спині</li></ul>"),
   ("7. Useful phrases", "<ul><li><b>do your best</b> = зробити все, що можеш</li><li><b>be proud of</b> someone / yourself: <i>You can be proud of yourself.</i></li><li><b>It has to do with …</b> = це пов’язано з …: <i>It has nothing to do with money.</i></li><li><b>fake it till you make it</b> = поводься впевнено, поки не навчишся</li><li><b>leave your comfort zone</b></li><li>Language names: <b>Ukrainian, English, Italian</b> (not <i>Ukraine language</i>)</li></ul>")],
 "next": "<b>This week:</b><ol><li><a href='../lessons/9a/all/hw.html'>Homework 9A</a> (exercises 3–8): words for visiting places, the Istanbul listening, <i>Have you been to …?</i></li><li><a href='../lessons/9a/all/places.html'>My places: You should! Don’t!</a> (exercises 9–11): eight places in your city, four good places and two bad ones with <i>should / shouldn’t / must / mustn’t / don’t</i> and <b>why</b>.</li><li>Record a <b>40-second voice message in Telegram</b>: recommend one place to a visitor (the plan is on the “My places” page).</li><li>Every day, say three sentences about a place out loud and check the verb: <i>It <b>is</b> beautiful. There <b>are</b> nice cafés. You <b>should go</b>.</i></li></ol><b>Next lesson.</b> We finish 9A: your places in conversations and the tourist roleplay (a local person and a tourist)."},
]
