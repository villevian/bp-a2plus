# Oleksandra · General + Business English (project management) · first lesson 22.12 (Fireflies 01MAEFN8ZE18N7YD7ZGZV4AQNY)
# Build: python3 build_feedback.py oleksandra /home/claude/ge-oleksandra/feedback
# Privacy: family, health, city and leave details from the lesson stay off the page.
GOAL = {"level": 4, "label": "Confident B2"}

FOCUS = [
 ("1. Project management in phrases", "Learn words together with their partners: <i>meet a deadline, mitigate a risk, reach a milestone, keep stakeholders in the loop</i>. Phrases come out faster than single words you have to build into a sentence."),
 ("2. Past simple for finished stories", "When the story is over, the verb is past simple: <i>I <b>studied</b> with her for four years. She <b>showed</b> me. She said she <b>had</b> already taught me everything.</i>"),
 ("3. A ready phrase instead of “How to say?”", "You asked <i>How to say?</i> about 11 times. Asking is a great strategy. Now let’s make it sound natural: <i>What’s the word… · How can I put it… · Let me say it another way.</i>")]

WORD_PROMPT = """Make a learning card for an English word or phrase. My level is B1+, my goal is confident B2. I'm moving into project management, so I need English for planning, deadlines, risks, meetings and business communication, and also for everyday life. Write the explanations in Russian and the examples in English.

1. The word, part of speech and IPA transcription (international only), with the stress marked.
2. The meaning in simple English + translation, and how the meaning changes in different contexts. For a noun: countable or uncountable.
3. Collocations: 6–8 of the most common word combinations, with translation.
4. Prepositions and patterns (for example: follow up on + noun, responsible for + -ing).
5. Examples: 2 sentences at B1+ level and 2 harder ones (B2). One from project management (deadlines, risks, meetings), one from everyday life.
6. Nuances: similar words and the difference between them (for example: mitigate / reduce / avoid / minimise a risk).
7. Word family: other parts of speech.
8. A typical mistake Russian and Ukrainian speakers make with this word, and the correct version.

Word: [WORD]"""

LESSONS = [{
 "date": "2026-12-22", "datehuman": "22 December 2026",
 "title": "First lesson: your English story and the road to B2",
 "points": ["Tell me about yourself", "Your English story and goals", "feel like, not feel myself", "Lexical approach: mitigate risks", "Spaced repetition"],
 "lead": "Our first lesson, and a very good start. You speak fluently: you told your whole English story, from your first lesson with pictures of a fox and a frog to university, in a clear order and without stopping. Your vocabulary is better than you think, and you understood me without problems. Now we polish it: phrases from project management, past simple in your stories, and a natural way to ask for a word.",
 "better_title": "Strong moments today",
 "level": {"overall": 2.7, "label": "Strong B1",
   "skills": [("Speaking · fluency", 3, "B1+"), ("Speaking · accuracy", 2.3, "B1"), ("Listening", 3, "B1+"), ("Vocabulary", 2.6, "B1"), ("Grammar", 2.5, "B1"), ("Pronunciation", 3, "B1+")],
   "note": "Starting point. AI estimate from the lesson recording (CEFR descriptors), checked by your teacher. A first meeting is mostly free conversation, so this is an approximate estimate. You have a very good potential for B1+ soon."},
 "speed": {"wpm": 104, "fillers": "—", "fillgoal": 8, "real": 104, "share": 29,
   "note": "First measurement: your longer answers (your English story, your plans, project management).",
   "tip": "<b>About 104 words a minute is already B2 speed.</b> You don’t need to speak faster. You need the right phrase ready, so you don’t stop to ask <i>How to say?</i> Today I talked a lot because I was showing you how we will work. From next lesson, you talk more: our goal is 60–70% of the lesson."},
 "better": [
   "<i>I think it would be great if I could improve my vocabulary.</i> A perfect second conditional, used naturally.",
   "<i>If I decided to start in January, I think I could then say, “I will wait.”</i> Second conditional again, and a very honest idea.",
   "<i>I like to check if everything meets the deadline.</i> <b>meet the deadline</b> is exactly the project management collocation we need.",
   "<i>Sometimes it is very difficult for me to understand what other people say, especially native speakers.</i> Correct word order after <i>what</i>.",
   "<i>I have already forgotten everything I knew before.</i> Present perfect with <i>already</i>, exactly right.",
   "You corrected yourself in real time: <i>demandable… in demand. In demand is better.</i> That is how a strong learner works."],
 "well": [
   "<b>Fluency:</b> long answers in a clear order, from school to university and today.",
   "<b>Listening:</b> you followed natural speech for the whole lesson.",
   "<b>Learning strategy:</b> when a word didn’t come, you asked for it and used it straight away: <i>activities, in demand, a third grader</i>.",
   "<b>You know your goal:</b> a confident B2, general English plus project management: planning, deadlines, risks, decisions and meetings.",
   "<b>You know yourself as a learner:</b> words without context don’t work for you. That is exactly why we learn in phrases and real situations."],
 "did": [
   "<b>Tell me about yourself:</b> the first question at every job interview.",
   "<b>Your English story:</b> private lessons from third grade, exams, a university teacher, English and Chinese at university.",
   "<b>Your goals:</b> an online job, project management, a confident B2. One lesson a week plus about 30 minutes of homework every day.",
   "<b>feel like, not feel myself:</b> <i>I feel like a driver. I feel like a cherry right now. I don’t feel like myself today.</i>",
   "<b>School words:</b> <i>I was in third grade / I was a third grader</i> (not <i>a pupil of the third form</i>).",
   "<b>How we will work:</b> your personal page, feedback after every lesson, homework that comes straight to me, and the flipped classroom: you watch, read and learn words at home, and in class we speak.",
   "<b>Lexical approach:</b> collocations, not single words: <i>mitigate potential risks, mitigate the impact, mitigate the damage</i>, and the difference between <i>avoid, reduce, minimise</i> and <i>mitigate</i>.",
   "<b>Spaced repetition:</b> review a new phrase tomorrow, then after 2 days, 4 days, a week, two weeks and a month.",
   "<b>Listening tips:</b> short videos and TED Talks at your level every morning instead of long series."],
 "errors": [
   ("1. feel like + noun", "I feel myself a driver · I feel myself like a cleaner", "I feel like a driver · I feel like a cleaner",
    "<i>feel myself</i> means “touch myself”. For “I feel like someone” we say <b>feel like + noun</b>. <span class=\"ua\">feel myself = «торкаюся себе». «Почуваюся як…» = feel like + іменник.</span>"),
   ("2. School years", "I was a third-grade school student · a pupil of the third form", "I was in third grade · I was a third grader",
    "<i>pupil</i> and <i>form</i> sound very old. Today we say <b>grade</b>. <span class=\"ua\">pupil і form — застарілі слова. Сьогодні кажуть grade.</span>"),
   ("3. Past simple for finished stories", "I have been learning English with that teacher for three or four years · Her showed me her love for this language",
    "I studied English with that teacher for three or four years · She showed me her love for this language",
    "The lessons are over, so the verb is past simple (present perfect continuous = it still continues now). The subject is <b>she</b>, not <i>her</i>. <span class=\"ua\">Ці уроки закінчились, тому past simple. Підмет — she, а не her.</span>"),
   ("4. said / told + reported speech", "My teacher told that she has already taught everything she knew", "My teacher told me / said that she had already taught me everything she knew",
    "<b>tell + person</b> (told me), <b>say</b> without a person. In a story about the past, <i>has taught</i> becomes <b>had taught</b>. <span class=\"ua\">told + кому (told me), said — без «кому». У розповіді про минуле has taught → had taught.</span>"),
   ("5. make myself do", "I cannot make myself doing this", "I can’t make myself do this",
    "After <b>make someone</b> the verb has no <i>to</i> and no <i>-ing</i>. <span class=\"ua\">Після make someone — дієслово без to і без -ing.</span>"),
   ("6. Word order: even, always", "I even don’t know · she wants to be always with me", "I don’t even know · she always wants to be with me",
    "Words like <i>even, always, often</i> go after <i>don’t / can’t / be</i> and before the main verb. <span class=\"ua\">even, always стоять після don’t / can’t і перед основним дієсловом.</span>"),
   ("7. Russian words in disguise", "demandable · I’d like to try myself at project management · private lessons at another teacher · That were very interesting lessons",
    "in demand · I’d like to try my hand at project management · private lessons with another teacher · Those were very interesting lessons",
    "These are word-for-word translations. English says <b>in demand</b>, <b>try my hand at</b>, lessons <b>with</b> a teacher, and <b>those</b> for plural. <span class=\"ua\">Це дослівний переклад. Англійською: in demand, try my hand at, lessons with a teacher, those для множини.</span>")],
 "h_ua": {"th4": "Why · Чому"},
 "checktip": "Your grammar base is good. Most of these are habits from speaking too little, not gaps in knowledge. A quick check for your stories: is it finished? Then <b>past simple</b>.",
 "rules": [
   ("1. feel / feel like", "<ul><li><b>feel + adjective</b>: <i>I feel tired. I don’t feel very well today.</i></li><li><b>feel like + noun</b> = I feel as if I am: <i>I feel like a driver.</i></li><li><b>feel like + noun / -ing</b> = I want: <i>I feel like a cherry. I don’t feel like cooking today.</i></li><li><i>I don’t feel like myself today</i> = I’m not my usual self.</li><li>Never <i>feel myself</i> for emotions. <span class=\"ua\">Ніколи feel myself для почуттів.</span></li></ul>"),
   ("2. Past simple or present perfect", "<ul><li>Finished time or a finished story → <b>past simple</b>: <i>I studied with her for four years. She showed me…</i></li><li>Life up to now or a result now → <b>present perfect</b>: <i>I have already forgotten a lot.</i></li><li>Still going on now → <b>present perfect continuous</b>: <i>I’ve been studying English since September.</i></li></ul>"),
   ("3. say or tell", "<ul><li><b>tell + person</b>: <i>She told me (that)…</i></li><li><b>say</b> without a person: <i>She said (that)…</i></li><li>In a story about the past, move one step back: <i>has taught → had taught, can → could, will → would</i>.</li></ul>"),
   ("4. make / let someone do", "<ul><li><b>make + someone + verb</b> (no to, no -ing): <i>I can’t make myself do it. She made me study.</i></li><li>Same with <b>let</b>: <i>Let me think.</i></li></ul>"),
   ("5. Where to put even, always, often", "<ul><li>Before the main verb: <i>I always check the deadline.</i></li><li>After <i>don’t, can’t, be</i>: <i>I don’t even know. She is always busy.</i></li></ul>"),
   ("6. Instead of “How to say?”", "<ul><li><i>What’s the word for…? · How can I put it… · Let me say it another way. · It’s like a… · I mean…</i></li><li>Or describe it: <i>the person who brings children to activities</i>. It keeps the conversation going.</li></ul>")],
 "extra": [
   ("Words and phrases from today",
    '<p class="muted">Learn the whole phrase, not only the word.</p><div class="tbl"><table><tr><th>Phrase</th><th>Meaning</th><th>Example</th></tr>'
    '<tr><td class="p">feel like + noun</td><td>feel as if you are <span class="ua">почуватися як</span></td><td><i>Some days I feel like a taxi driver.</i></td></tr>'
    '<tr><td class="p">feel like + -ing</td><td>want to do <span class="ua">хотіти щось зробити</span></td><td><i>I don’t feel like cooking today.</i></td></tr>'
    '<tr><td class="p">be in demand</td><td>many people need it <span class="ua">бути затребуваним</span></td><td><i>Project managers are in demand in many industries.</i></td></tr>'
    '<tr><td class="p">I was in third grade</td><td>at school, year 3 <span class="ua">я була в третьому класі</span></td><td><i>I started English when I was in third grade.</i></td></tr>'
    '<tr><td class="p">meet a deadline</td><td>finish on time <span class="ua">вкластися в дедлайн</span></td><td><i>I like checking that everything meets the deadline.</i></td></tr>'
    '<tr><td class="p">mitigate a risk</td><td>plan ahead to soften a risk you expect <span class="ua">пом’якшити ризик, «підстелити подушку»</span></td><td><i>We started early to mitigate the risk of a late delivery.</i></td></tr>'
    '<tr><td class="p">mitigate the impact / the damage</td><td>make the effect less bad <span class="ua">пом’якшити вплив / зменшити шкоду</span></td><td><i>A plan B can mitigate the impact of a delay.</i></td></tr>'
    '<tr><td class="p">avoid / reduce / minimise a risk</td><td>not take it / make it smaller / as small as possible</td><td><i>We avoided the risk by not launching in December.</i></td></tr>'
    '<tr><td class="p">a side hustle</td><td>extra work besides your main job <span class="ua">підробіток</span></td><td><i>Teaching started as a side hustle.</i></td></tr>'
    '<tr><td class="p">a subtle hint</td><td>a very small, indirect sign <span class="ua">тонкий натяк</span></td><td><i>She gave me a subtle hint that the deadline was close.</i></td></tr>'
    '<tr><td class="p">postpone something</td><td>move it to a later time <span class="ua">відкладати</span></td><td><i>I didn’t want to postpone my studies until January.</i></td></tr>'
    '<tr><td class="p">get used to + -ing</td><td>become comfortable with it <span class="ua">звикати до</span></td><td><i>Listen every morning and you’ll get used to hearing English.</i></td></tr>'
    '</table></div>'),
   ("Word card prompt for ChatGPT",
    '<p style="margin:0">When you meet a new word, ask ChatGPT for a full word card, like I showed you with <i>mitigate risks</i>. Copy the prompt and replace <b>[WORD]</b> with your word. Then pick 2–3 collocations you will really use.</p>'
    '<pre class="pr">' + WORD_PROMPT.replace("&", "&amp;").replace("<", "&lt;") + '</pre><button class="cp" onclick="cpy(this)">Copy prompt</button><a href="word-card-prompt.md" download>Download .md</a>'
    '<p class="muted" style="margin-top:10px">How to learn the words, step by step, and your first materials: <a href="../lessons/starter-2026-12-22.html">Your starter pack</a>.</p>')],
 "next": "<b>Next lesson:</b> once a week, we’ll agree the day and time. <b>Before it:</b> your starter pack: project management phrases, a listening about a project meeting, your mistakes from today and a 1-minute “Tell me about yourself” for a project management interview. About 30 minutes a day: choose what you feel like doing today."
}, {
 "date": "2026-12-29", "datehuman": "29 December 2026",
 "title": "to do or doing? Gerund and infinitive, and Reddit stories",
 "points": ["Gerund or infinitive", "Colour groups: to do / doing", "After prepositions: -ing", "stop doing / stop to do", "Reddit drama", "Transferable skills: next topic"],
 "focus": [
   ("1. to do or doing?", "Learn verbs together with their pattern: <i>refuse to do, enjoy doing, let someone do</i>. When you write a verb in your vocabulary, write the pattern too: <i>intend to do something, avoid doing something</i>."),
   ("2. get used to / be used to + -ing", "Here <i>to</i> is a preposition, so the next verb takes <b>-ing</b>: <i>I’m getting used to listening to English.</i>"),
   ("3. A ready phrase instead of “How to say?”", "Keep using <i>What’s the word… · How can I put it… · Let me say it another way.</i> It keeps you speaking English.")],
 "lead": "Today was a big grammar lesson, so I talked more than usual. You followed the whole explanation of gerund and infinitive, and then used it straight away in the Reddit drama posts: <i>I refused to sit, I can’t stand losing arguments, he seems to believe, he managed to find</i>. You corrected yourself several times, and every time you chose the right form. At the start you also spoke freely and in long sentences, without stopping.",
 "better_title": "Strong moments today",
 "level": {"overall": 2.7, "label": "Strong B1",
   "skills": [("Speaking · fluency", 3, "B1+"), ("Speaking · accuracy", 2.4, "B1"), ("Listening", 3, "B1+"), ("Vocabulary", 2.6, "B1"), ("Grammar", 2.6, "B1"), ("Pronunciation", 3, "B1+")],
   "note": "AI estimate from the lesson recording (CEFR descriptors), checked by your teacher. Today was mostly a grammar explanation, so there was less free speaking than usual. Grammar goes up a little: you used verb patterns correctly in the Reddit stories."},
 "speed": {"wpm": 126, "fillers": "4.5", "fillgoal": 8, "real": 120, "share": 24,
   "note": "Measured on your longer answers at the start of the lesson, when you spoke freely.",
   "tip": "<b>About 120 words a minute is B2 speed.</b> Your pace is fine. Today I explained a lot of grammar, so you spoke about a quarter of the time. From the next lesson, you talk more: we start speaking about your skills."},
 "better": [
   "<i>Everyone has the right to choose when to celebrate.</i> A clear opinion in a natural phrase: <b>have the right to do</b> + a question word with <b>to</b>.",
   "<i>I cannot judge them.</i> Short and exactly right.",
   "<i>I refused to sit here for three hours.</i> You stopped, thought, and chose <b>refuse to do</b>.",
   "<i>I can’t stand losing arguments. I just can’t help laughing.</i> Two <b>-ing</b> patterns in a row, both correct.",
   "<i>He seems to believe that the fridge has a secret back wall.</i> You changed <i>seems believing</i> to <b>seems to believe</b> by yourself.",
   "<i>He denies asking for help. I don’t mind helping him. I expect a 40-year-old man to manage a fridge.</i> Three different patterns, all correct.",
   "<i>Last week he managed to find the butter on his own.</i> You corrected <i>managed finding</i> to <b>managed to find</b>: that’s how a strong learner works.",
   "<i>I consider him to be reliable.</i> A B2 pattern, used naturally."],
 "well": [
   "<b>Fluency:</b> at the start you spoke in long, connected sentences and explained your opinion with reasons.",
   "<b>Listening:</b> you followed a long grammar explanation and the examples without problems.",
   "<b>Self-correction:</b> <i>to sit, seems to believe, denies asking, managed to find</i>: you noticed and fixed the form yourself.",
   "<b>Questions:</b> you asked exactly what you needed: <i>Stop doing or stop to do?</i> and <i>What is AITA?</i>",
   "<b>Learning habit:</b> you listen to English and try to catch every word. That is the best way to get used to listening to native speakers."],
 "did": [
   "<b>Gerund or infinitive:</b> after some verbs we use <i>to do</i>, after others <i>doing</i>, after <i>make / let / help + someone</i> just <i>do</i>.",
   "<b>Colour groups:</b> the blue verbs take <i>to</i> (<i>afford, arrange, choose, hope, manage, offer, plan, refuse</i>), the pink verbs take <i>-ing</i>.",
   "<b>Pink verbs:</b> feelings and attitude (<i>like, love, enjoy, can’t stand, feel like, prefer, hate, fancy</i>) and start / continue / finish (<i>go on, continue, finish, give up</i>), plus <i>admit, appreciate, avoid, consider, delay</i>.",
   "<b>would like / would love / would prefer + to do</b>, but <b>like / love / prefer + doing</b>.",
   "<b>After a preposition → -ing:</b> <i>be used to doing, get used to listening, look forward to seeing</i>. Here <i>to</i> means direction, it isn’t part of the verb.",
   "<b>Phrasal verbs + -ing:</b> <i>I gave up smoking. I put off washing the dishes.</i>",
   "<b>-ing as the subject:</b> <i>Walking is healthy. Smoking is dangerous. Implementing new technology involves training people.</i>",
   "<b>to do = in order to:</b> <i>I went to the meetup to meet people.</i>",
   "<b>stop doing / stop to do:</b> <i>I stopped smoking</i> (I quit) · <i>I stopped to buy coffee</i> (I stopped in order to buy).",
   "<b>Reddit drama, part 1:</b> real-life stories with gaps, read aloud and filled in together.",
   "<b>Your new tools:</b> the Grammar section, your vocabulary and the glossary on your page.",
   "<b>Next topic:</b> transferable skills, the skills you take from one job to another: communication, flexibility, integrity."],
 "errors": [
   ("1. get used to + -ing", "to get used to listen · to adjust to her speaking", "to get used to listening · to get used to her voice",
    "After <b>get used to / be used to</b> the verb takes <b>-ing</b>, because <i>to</i> is a preposition. <i>adjust</i> is more about changing settings or conditions: <i>adjust the volume</i>. <span class=\"ua\">Після get used to дієслово з -ing, бо to тут прийменник. adjust частіше про налаштування: adjust the volume.</span>"),
   ("2. Schools", "junior school · I visited middle school", "primary school / elementary school · I attended middle school",
    "We say <b>primary</b> (UK) or <b>elementary</b> (US) school, then middle school and high school. We <b>attend</b> or <b>go to</b> school, we don’t <i>visit</i> it. <span class=\"ua\">Кажемо primary або elementary school. Школу attend або go to, не visit.</span>"),
   ("3. say + to someone", "if someone says me Merry Christmas", "if someone says Merry Christmas to me · if someone wishes me a Merry Christmas",
    "<b>say something to someone</b>, or <b>tell someone</b>. Without <i>to</i>, <i>say me</i> is wrong. <span class=\"ua\">say something to someone або tell someone. say me без to — помилка.</span>"),
   ("4. let someone do", "Let him mistake", "Let him make a mistake",
    "After <b>let + someone</b> comes a verb without <i>to</i>. <i>mistake</i> here is a noun, so we need a verb: <b>make a mistake</b>. <span class=\"ua\">Після let + хтось — дієслово без to. mistake тут іменник, тому make a mistake.</span>"),
   ("5. Pink verbs: consider, practise", "I consider to do something · I practice to do", "I’m considering doing something · I practise doing it",
    "<b>consider</b> and <b>practise</b> take <b>-ing</b>. With a person, <i>consider him to be reliable</i> is also correct. <span class=\"ua\">consider і practise — з -ing. Про людину: consider him to be reliable — теж правильно.</span>"),
   ("6. Right now → present continuous", "What do you do? (about this moment)", "What are you doing?",
    "For something happening right now we use present continuous. <i>What do you do?</i> means “What is your job?” <span class=\"ua\">Про те, що відбувається зараз, — present continuous. What do you do? = «Ким ви працюєте?»</span>")],
 "h_ua": {"th4": "Why · Чому"},
 "checktip": "Most of these come from translating word for word. A quick check: after a preposition or <i>get used to</i>, always <b>-ing</b>.",
 "rules": [
   ("1. to do or doing", "<ul><li><b>to do</b>: <i>afford, agree, arrange, choose, decide, expect, hope, learn, manage, offer, plan, promise, refuse, seem, want, would like / love / prefer</i>.</li><li><b>doing</b>: feelings (<i>like, love, enjoy, can’t stand, prefer, hate, fancy, feel like</i>), start / continue / finish (<i>go on, continue, finish, give up</i>) and <i>admit, appreciate, avoid, consider, delay, deny, imagine, mind, practise, suggest</i>.</li><li><b>do</b> (no to): <i>make / let / help + someone</i>: <i>I will make you cry. Let him make a mistake.</i></li></ul>"),
   ("2. Always -ing", "<ul><li>After a preposition: <i>be good at doing, be afraid of doing, look forward to doing, be used to doing, get used to doing</i>.</li><li>After phrasal verbs: <i>give up smoking, put off washing the dishes</i>.</li><li>At the start of a sentence, as the subject: <i>Walking is healthy.</i></li></ul>"),
   ("3. to do = in order to", "<ul><li>To say why: <i>I went to the meetup to meet people. I stopped to buy coffee.</i></li><li>Compare: <i>I stopped smoking</i> = I quit.</li></ul>"),
   ("4. Write the pattern in your vocabulary", "<ul><li>Not just <i>intend</i>, but <b>intend to do something</b>.</li><li>Not just <i>avoid</i>, but <b>avoid doing something</b>.</li><li>Then you learn the word and the grammar at the same time.</li></ul>")],
 "extra": [
   ("Words and phrases from today",
    '<p class="muted">Learn the whole phrase, not only the word.</p><div class="tbl"><table><tr><th>Phrase</th><th>Meaning</th><th>Example</th></tr>'
    '<tr><td class="p">get used to + -ing</td><td>become comfortable with something new <span class="ua">звикати до</span></td><td><i>I’m getting used to listening to native speakers.</i></td></tr>'
    '<tr><td class="p">adjust (the volume)</td><td>change a setting a little <span class="ua">налаштувати, відрегулювати</span></td><td><i>Can you adjust the volume, please?</i></td></tr>'
    '<tr><td class="p">attend school / a meeting</td><td>go to and be there <span class="ua">відвідувати</span></td><td><i>My son attends primary school.</i></td></tr>'
    '<tr><td class="p">primary / elementary school</td><td>school for young children <span class="ua">початкова школа</span></td><td><i>English starts in primary school.</i></td></tr>'
    '<tr><td class="p">judge someone</td><td>decide that someone is good or bad <span class="ua">засуджувати</span></td><td><i>I cannot judge them.</i></td></tr>'
    '<tr><td class="p">have the right to do</td><td>be allowed to choose <span class="ua">мати право</span></td><td><i>Everyone has the right to choose.</i></td></tr>'
    '<tr><td class="p">integrity</td><td>being honest and doing the right thing <span class="ua">чесність, порядність</span></td><td><i>You find a wallet and look for the owner: that’s integrity.</i></td></tr>'
    '<tr><td class="p">flexibility</td><td>being ready to change your plans or way of working <span class="ua">гнучкість</span></td><td><i>Flexibility matters when the project plan changes.</i></td></tr>'
    '<tr><td class="p">give up / put off + -ing</td><td>stop doing / do it later <span class="ua">кинути / відкласти</span></td><td><i>I put off washing the dishes.</i></td></tr>'
    '<tr><td class="p">AITA</td><td>Reddit: “Am I the a**hole?”, people ask if they were wrong <span class="ua">«Я неправа?»</span></td><td><i>AITA for refusing to watch the match again?</i></td></tr>'
    '</table></div>'),
   ("Word card prompt for ChatGPT",
    '<p style="margin:0">For a new word, ask ChatGPT for a full word card. Copy the prompt and replace <b>[WORD]</b>. For verbs, ask it to show the pattern: <i>to do</i> or <i>doing</i>.</p>'
    '<pre class="pr">' + WORD_PROMPT.replace("&", "&amp;").replace("<", "&lt;") + '</pre><button class="cp" onclick="cpy(this)">Copy prompt</button>')],
 "next": "<b>Next lesson:</b> Tuesday, 12 January, at 11:00 (no lesson next week). <b>Homework:</b> <a href=\"../lessons/hw-2026-12-29.html\">Homework after 29 December</a>: Reddit drama part 1, the article “The skills that survive AI” and a short text about your skills. Keep listening to English every day."
}]
