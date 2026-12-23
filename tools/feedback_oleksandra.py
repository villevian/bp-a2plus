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
}]
