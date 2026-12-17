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
{
 "date": "2026-12-17", "datehuman": "17 December 2026",
 "title": "Have you ever been to…? Places to recommend and to skip",
 "points": ["Small talk: the Santa Run on Sunday", "Homework 9A: listening is the hardest part", "Have you ever been to …? Yes, I have. / No, I haven’t.", "Recommending a place and saying why", "New words: crowds, get robbed, noisy, very few people"],
 "lead": "A speaking lesson. You told me about your Santa Run on Sunday, we checked homework 9A, and then you recommended places like a local guide: <i>I would recommend Old Town. There are quiet streets. A lot of people walk around the Old Town.</i> You also remembered <b>few</b>: you were the only one of my six students today who did. The main thing to work on now is the order of words in a sentence and the little words: <i>been <b>to</b> France</i>, <i>visit New York</i> (no <i>in</i>).",
 "level": {"overall": 1.7, "label": "A2−",
   "skills": [("Speaking · accuracy", 1.3, "A1+"), ("Speaking · fluency", 1.7, "A2−"), ("Listening", 2.0, "A2"), ("Vocabulary", 2.0, "A2"), ("Grammar", 1.3, "A1+"), ("Pronunciation", 1.7, "A2−")],
   "note": "AI estimate from the English part of the lesson, checked by your teacher. More full sentences than on Tuesday, and you used the words from 9A without help. Part of the lesson was in Russian, so the estimate is approximate."},
 "speed": {"wpm": 55, "fillers": "—", "fillgoal": 8, "real": 50, "share": 30,
   "note": "Approximate: the recording sometimes mixed up our voices. More full sentences than on Tuesday.",
   "tip": "<b>You are building longer sentences.</b> Keep the order in your head: <b>who – does – what – where</b>: <i>I / would recommend / Old Town. You / can see / beautiful buildings / there.</i>"},
 "better": [
   "<b>You remembered a word from earlier lessons:</b> <i>A few people.</i> → <i>Very few people.</i> The only student today who did!",
   "<b>You took corrections at once:</b> <i>visit in New York</i> → <i>Visit New York.</i> · <i>you rob</i> → <i>You can get robbed.</i>",
   "<b>You noticed a hard word in the listening</b> (<i>town center</i>) and listened four times to get it.",
   "<b>You remembered noisy</b> by yourself: <i>Noisy.</i>"],
 "well": [
   "<b>A clear answer with a reason:</b> <i>I’m fine because today I’m not very busy.</i>",
   "<b>is / are, correct:</b> <i>A lot of people are sick.</i> · <i>There are quiet streets.</i>",
   "<b>A short answer, correct:</b> <i>Have you ever been to New York? — No, I haven’t.</i>",
   "<b>Recommending like a local:</b> <i>I would recommend Old Town. A lot of people walk around the Old Town.</i>",
   "<b>A good reason:</b> <i>It’s good for you to walk. Fresh air. Beautiful view.</i>",
   "<b>Nice adjectives:</b> <i>very friendly people, very tasty coffee, very noisy</i>.",
   "<b>A useful phrase:</b> <i>go for a long walk</i>."],
 "did": [
   "<b>Small talk:</b> who is sick at work, the weather, and your Santa Run on Sunday. New: <i>a five-kilometer race / a 5K</i>, <i>a Santa hat</i>, <i>striped elf socks</i>, <i>a bad headache</i>.",
   "<b>Homework 9A:</b> what was hard (the listening) and why writing longer answers helps you speak.",
   "<b>Your progress page:</b> your speaking speed is stable, and the grammar to repeat: word order, future forms, modal verbs, present continuous.",
   "<b>9B, Have you ever …?</b> France, New York, a trip by car (1,500 km, about 16 hours), miles and kilometers.",
   "<b>Places to recommend and to skip:</b> Old Town and the mountain trail (yes), the street market (no: crowds, noise, you can get robbed)."],
 "errors": [
   ("1. been to + country " + U("найважливіше"), "Have you ever been in French? · where were you in French", "Have you ever been to France? " + U("France = Франція, French = французький")),
   ("2. visit + place, no in", "we want to visit in New York", "We want to visit New York."),
   ("3. Past: I had", "yesterday and early morning I have is a very headache", "Yesterday and early this morning I had a bad headache. " + U("bad = сильний")),
   ("4. would recommend", "I recommended Old Town.", "I would recommend Old Town. " + U("я б порадила")),
   ("5. there are", "it’s a beautiful buildings · history center", "There are beautiful buildings. · the historical center"),
   ("6. Right word", "I don’t like grooves · you rob", "I don’t like crowds. · You can get robbed. " + U("тебе можуть пограбувати")),
   ("7. should", "should you (go there)", "You really should go there!"),
   ("8. after + -ing", "after buy car Tesla", "after buying a Tesla"),
   ("9. much more", "Maybe very more.", "Maybe much more.")],
 "checktip": "Before you finish a sentence, check the order: <b>who – does – what – where</b>: <i>I <b>would recommend</b> Old Town. <b>Have</b> you ever <b>been to</b> France?</i>",
 "rules": [
   ("1. Have you ever been to …?", "<ul><li><b>been to</b> + place: <i>Have you ever been to France / New York / Italy?</i></li><li><b>Yes, I have.</b> I’ve been there once / twice. · <b>No, I haven’t.</b> / No, never.</li><li>Country or language? <b>France</b> = Франція, <b>French</b> = французька. <b>Italy</b> / <b>Italian</b>. <b>Ukraine</b> / <b>Ukrainian</b>.</li></ul>"),
   ("2. visit, go to, be in", "<ul><li><b>visit</b> + place (no preposition): <i>I want to visit New York.</i></li><li><b>go to</b> + place: <i>We want to go to New York.</i></li><li><b>be in</b> + place now: <i>I’m in Jacksonville.</i></li></ul>"),
   ("3. Recommending a place", "<div class='tbl'><table><tr><th>Yes</th><th>No</th></tr><tr><td><i>I would recommend Old Town.</i></td><td><i>I wouldn’t go to the street market.</i></td></tr><tr><td><i>You really should go there!</i></td><td><i>You should skip it.</i></td></tr><tr><td><i>There are quiet streets and beautiful buildings.</i></td><td><i>There are big crowds. It’s very noisy.</i></td></tr><tr><td><i>It’s good for you to walk. There’s fresh air.</i></td><td><i>You can get robbed.</i></td></tr></table></div><p>Always say <b>why</b>.</p>"),
   ("4. a lot of / few", "<ul><li><b>a lot of</b> people = багато людей</li><li><b>a few</b> people = кілька людей</li><li><b>very few</b> people = дуже мало людей: <i>There are very few people on the trail.</i></li></ul>"),
   ("5. Word order", "<p><b>who – does – what – where – when</b>:<br><i>I / ran / a 5K race / in Jacksonville / last year.</i><br><i>We / want to visit / New York / next year.</i></p>"),
   ("6. Words from today", "<ul><li><b>a five-kilometer race</b> / <b>a 5K</b> · <b>a Santa hat</b> · <b>striped elf socks</b> (striped = смугастий)</li><li><b>a fever</b> = температура · <b>a bad headache</b> = сильний головний біль</li><li><b>crowds</b> = натовп · <b>noisy</b> = галасливий · <b>get robbed</b> = бути пограбованим</li><li><b>the historical center</b> · <b>fresh air</b> · <b>a beautiful view</b> · <b>go for a long walk</b> · <b>meditate</b></li><li>1 mile = 1.6 km</li></ul>")],
 "next": "<b>This week:</b><ol><li><a href='../lessons/9b/all/hw.html'>Homework 9B</a>: <i>been to</i>, <i>visit</i>, recommending places, a few / very few, and a voice message.</li><li>Record a <b>40-second voice message in Telegram</b>: one place you would recommend and one you would skip, and why (the plan is on the homework page).</li></ol><b>Next lesson.</b> We continue 9B: past participles (<i>been, seen, tried, eaten</i>), present perfect or past simple, and <i>Have you ever …?</i> questions about your life."},
]
