GOAL = {'level': 2, 'label': 'B1', 'label_ua': 'B1'}
LESSONS = [{'date': '2026-11-30',
 'datehuman': '30 November 2026',
 'title': 'The big contract: your first presentation',
 'lead': 'A really good lesson! You wrote your presentation yourself, without ChatGPT, and gave it from start to finish: aim, plan, how the app works, the end and questions. Your next step: speak '
         'more freely in the Q&A, and check the small words (-s, its, let me).',
 'level': {'overall': 0.8,
           'label': 'A2+',
           'skills': [('Prepared speaking / writing', 1.3, 'A2+'),
                      ('Vocabulary', 1.1, 'A2+'),
                      ('Grammar accuracy', 0.6, 'A2'),
                      ('Spontaneous speaking (Q&A)', 0.4, 'A2'),
                      ('Pronunciation', 0.7, 'A2')],
           'note': 'AI estimate from the lesson recording (CEFR descriptors), checked by your teacher. Grey marks will show your earlier lessons, so you can see the line move.'},
 'speed': {'wpm': 56,
           'fillers': 7,
           'fillgoal': 4,
           'real': 52,
           'share': 24,
           'note': 'First measurement: your presentation (about 5 minutes, with my corrections in between). A new bar appears after every lesson.',
           'tip': '<b>For a presentation at A2+, 70–90 words a minute sounds calm and clear</b> (approximate). Today you spoke at 56 — you mostly read your notes, and that’s fine for a first '
                  'presentation. Read your text aloud 3 times, then tell it looking only at your slides (key words, not full sentences). Instead of <i>uh</i>, make a short silent pause.'},
 'better': ['You corrected yourself after one hint: <i>Let’s me tell you</i> → <i>Let me tell you</i>.',
            '<i>It allow</i> → <i>It allows</i>: you heard the mistake and fixed it.',
            '<i>for managing yourself finance</i> → <i>for managing your finances</i>.',
            'In the Q&A you found the right phrase: <i>I didn’t have much choice.</i>'],
 'well': ['<b>You wrote it yourself.</b> No ChatGPT — real English, and many good sentences.',
          '<b>Clear structure:</b> aim → <i>First… Then…</i> → how it works → the end → questions.',
          '<b>Correct phrases:</b> <i>Thank you for listening</i> (-ing after <i>for</i>!), <i>Does anyone have any questions?</i>',
          '<b>Good collocations from the unit:</b> <i>keep records, follow the link, practical skills, user-friendly interface.</i>',
          '<b>Smart questions:</b> word order in <i>Who is it designed for?</i>, <i>short</i> vs <i>shortly</i>, how they say <i>our product</i>.'],
 'did': ['<b>Unit 7 review:</b> fees, network and download speed, comparatives and superlatives, presenting.',
         '<b>Presenting phrases:</b> <i>Thank you for attending</i> (attend ≠ visit), <i>The aim of today’s presentation is…</i>, <i>First / Then / Finally</i> (also for stand-ups!), <i>Let’s start '
         'with / Let’s move on to</i>, <i>We’re based in…</i>, <i>We provide…</i>',
         '<b>Your text:</b> your web application for managing personal finances (your course capstone project). We corrected it together.',
         '<b>Your presentation</b> and a <b>Q&A</b>: why an expense tracker, who it is for, what is in the PDF reports, how you tested it.',
         '<b>Words:</b> <i>complete</i> (a project, the registration, a code review) vs <i>do / finish</i>; <i>short / shortly / in short / briefly</i>; <i>hard / hardly</i>.',
         '<b>Unit 7 test:</b> we looked at it together.'],
 'errors': [('1. it / he / she + -s<br><span class="ua">найчастіше</span>',
             'It allow to keep track… The application help users… The report include…',
             'It allows you to keep track… The application helps users… The report includes…'),
            ('2. Let me / let’s', 'Let’s me tell you about…', 'Let me tell you about… <span class="ua">(let’s = давай(те) разом)</span>'),
            ('3. your / yourself', 'for managing yourself finance · to control finance yourself', 'for managing your finances · to keep track of your finances'),
            ('4. its / it’s', 'thanks to it’s user-friendly interface', 'thanks to its user-friendly interface <span class="ua">(it’s = it is)</span>'),
            ('5. Words that change with -ly', 'I’ll explain shortly how it works.', 'I’ll explain briefly / in short how it works. <span class="ua">(shortly = незабаром)</span>'),
            ('6. Questions: word order', 'For who the application is designed?', 'Who is the application designed for?'),
            ('7. Collocations', 'get skills · control finance · make reports · register', 'develop skills · keep track of / manage your finances · generate reports · complete the registration'),
            ('8. Small words', 'on interviews · for last day · for specified period · start to use it', 'at / during interviews · for the past day · for a specified period · start using it'),
            ('9. be + adjective', 'I don’t ready. · I even didn’t think about it.', 'I’m not ready. · I didn’t even think about it.'),
            ('10. Passive <span class="ua">(вивчимо пізніше)</span>', 'The application created to develop my skills.', 'The application <b>was</b> created to develop my .NET skills.')],
 'checktip': 'Before you present or send a message, check the verbs after <b>it / he / she</b>: is there an <b>-s</b>? <i>It allows, it includes, it helps.</i>',
 'rules': [('1. Phrases for a presentation',
            '<ul><li><b>Start:</b> Good morning, everyone. My name is … and I’m a … · Thank you for attending.</li><li><b>Aim:</b> The aim of today’s presentation is to …</li><li><b>Plan:</b> First, '
            'I’ll tell you about … Then, I’ll explain … Finally, …</li><li><b>Main part:</b> So, let’s start with … · Let’s move on to … · We’re based in … · We provide …</li><li><b>Online:</b> Let '
            'me share my screen. · As you can see on this slide, …</li><li><b>End:</b> So, that’s the end of my presentation. Thank you for listening. Does anyone have any '
            'questions?</li><li><b>Q&A:</b> That’s a good question. · Go ahead. · I’ll check and email you.</li></ul>'),
           ('2. attend vs visit',
            '<ul><li><b>attend</b> = take part: attend a meeting / a conference / a lesson. <span class="ua">відвідувати як учасник</span></li><li><b>visit</b> = go to see a place or a person: visit '
            'a museum, visit my parents. <span class="ua">бути в гостях</span></li></ul>'),
           ('3. complete, do, finish',
            '<ul><li><b>complete</b> = finish and there is a result: complete a project / a course / the registration / a code review / the installation.</li><li><b>do</b> = the action: do a task, '
            'do homework.</li><li><b>finish</b> = stop doing: I finished setting it up (but some things are still open).</li><li>Пройти реєстрацію = <b>complete the registration</b>. Перейти за '
            'посиланням = <b>follow the link</b>.</li></ul>'),
           ('4. short / shortly / briefly · hard / hardly',
            '<ul><li><b>short</b> = короткий: a short video. <b>in short / briefly</b> = коротко: I’ll explain briefly.</li><li><b>shortly</b> = soon, незабаром: The meeting will start '
            'shortly.</li><li><b>hard</b> = наполегливо / важкий: I work hard. It’s a hard task.</li><li><b>hardly</b> = ледве: I hardly work. <span class="ua">майже не працюю</span></li></ul>'),
           ('5. it / he / she + -s',
            '<ul><li><i>The app <b>helps</b> users. It <b>allows</b> you to… It <b>includes</b>… It <b>works</b>.</i></li><li><b>allow</b> + person + to: <i>It allows <b>you / users</b> to keep '
            'track of…</i></li><li>No person? <i>With this app, <b>you can</b>… / <b>It is possible to</b>…</i></li></ul>'),
           ('6. let me / let’s · its / it’s',
            '<ul><li><b>Let me</b> tell you = дозвольте мені розповісти. <b>Let’s</b> start = давайте почнемо.</li><li><b>its</b> = його/її (for things): its interface. <b>it’s</b> = it is: It’s a '
            'web application.</li></ul>'),
           ('7. Questions with a preposition',
            '<p>The preposition goes to the <b>end</b>:</p><ul><li><i>Who is it designed <b>for</b>?</i> <span class="ua">Для кого?</span></li><li><i>What is it <b>about</b>? Where are you '
            '<b>from</b>? Who did you work <b>with</b>?</i></li></ul>'),
           ('8. Small words',
            '<ul><li><b>at / during</b> an interview (not on).</li><li><b>for the past</b> week = за останній тиждень · <b>last</b> week = минулого тижня.</li><li><b>start using</b> (more natural '
            'than start to use).</li><li><b>since</b> = так як / бо: <i>Since it’s a web application, you need to follow the link.</i></li><li><b>submit</b> = здати / відправити: <i>I tested it '
            'before submitting it.</i></li></ul>'),
           ('9. Collocations for your app',
            '<ul><li><b>keep track of</b> your finances / your spending</li><li><b>keep records of</b> expenses and income</li><li><b>generate reports</b> in PDF for a specified '
            'period</li><li><b>develop</b> my .NET skills · <b>practical skills</b> · a <b>capstone project</b></li><li>a <b>user-friendly</b> interface</li></ul>'),
           ('10. Pronunciation',
            '<ul><li><b>our</b> /aʊə/ — like <i>hour</i>; in fast speech it can sound like /ɑː/.</li><li><b>a</b> = /ə/ (short and weak); only the letter A is /eɪ/.</li><li>In fast speech, endings '
            'are almost silent — that’s normal. Subtitles help.</li></ul>')],
 'next': '<b>Thursday, 3 December, 13:00.</b> Before the lesson: do the <b>Unit 7 test</b> on your page (one try for each task!). In class we’ll work with the 7.4 video (listening: <i>our '
         'product</i>) and correct your writing from the test.',
 'ua': {'title': 'Великий контракт: ваша перша презентація',
        'lead': 'Дуже гарний урок! Ви самі, без ChatGPT, написали презентацію і провели її від початку до кінця: мета, план, як працює застосунок, завершення і запитання. Наступний крок: говорити '
                'вільніше під час запитань (Q&A) і перевіряти «маленькі» слова: -s після it, its / it’s, let me.',
        'level': {'overall': 0.8,
                  'label': 'A2+',
                  'skills': [('Prepared speaking / writing', 1.3, 'A2+'),
                             ('Vocabulary', 1.1, 'A2+'),
                             ('Grammar accuracy', 0.6, 'A2'),
                             ('Spontaneous speaking (Q&A)', 0.4, 'A2'),
                             ('Pronunciation', 0.7, 'A2')],
                  'note': 'Оцінка рівня за шкалою CEFR (A2 → B1 → B2…), зроблена ШІ за записом уроку і перевірена викладачем. Підготовлене мовлення (текст, який ви написали заздалегідь) у вас вже '
                          'A2+, а спонтанне (відповіді на запитання) — поки A2. Сірі позначки з’являтимуться після наступних уроків, і ви побачите, як рухається лінія.'},
        'speed': {'wpm': 56,
                  'fillers': 7,
                  'fillgoal': 4,
                  'real': 52,
                  'share': 24,
                  'note': 'Перший замір: ваша презентація (близько 5 хвилин, з моїми виправленнями). Після кожного уроку тут з’являтиметься новий стовпчик.',
                  'tip': '<b>56 слів на хвилину.</b> Для презентації на рівні A2+ спокійний і зрозумілий темп — приблизно 70–90 слів на хвилину. Сьогодні ви здебільшого читали нотатки, тому говорили '
                         'повільно, а це нормально для першої презентації. <b>Як тренуватися:</b> прочитайте свій текст уголос 3 рази, потім розкажіть його, дивлячись тільки на слайди (ключові '
                         'слова, не повні речення). Замість <i>uh</i> робіть коротку тиху паузу.'},
        'better': ['<i>Let’s me tell you</i> → <i>Let me tell you</i>: виправили самі після однієї підказки.',
                   '<i>It allow</i> → <i>It allows</i>: почули помилку і виправили.',
                   '<i>for managing yourself finance</i> → <i>for managing your finances</i>.',
                   'Під час запитань знайшли правильну фразу: <i>I didn’t have much choice.</i>'],
        'well': ['<b>Писали самі</b>, без ChatGPT: справжня англійська і багато правильних речень.',
                 '<b>Чітка структура:</b> мета → <i>First… Then…</i> → як це працює → завершення → запитання.',
                 '<b>Правильні фрази:</b> <i>Thank you for listening</i> (-ing після <i>for</i> — молодець!), <i>Does anyone have any questions?</i>',
                 '<b>Колокації з юніту:</b> <i>keep records, follow the link, practical skills, user-friendly interface.</i>',
                 '<b>Хороші запитання:</b> порядок слів у <i>Who is it designed for?</i>, різниця <i>short / shortly</i>, як звучить <i>our product</i>.'],
        'did': ['<b>Повторили Unit 7:</b> fees (види платежів), швидкість мережі та завантаження, порівняння (comparatives і superlatives), презентації.',
                '<b>Фрази для презентації:</b> <i>Thank you for attending</i> (attend ≠ visit), <i>The aim of today’s presentation is…</i>, <i>First / Then / Finally</i> (згодиться і для '
                'стендапів!), <i>Let’s start with / Let’s move on to</i>, <i>We’re based in…</i>, <i>We provide…</i>',
                '<b>Ваш текст:</b> вебзастосунок для обліку особистих фінансів (ваш дипломний capstone-проєкт). Виправили його разом.',
                '<b>Ваша презентація і Q&A:</b> чому саме трекер витрат, для кого він, що є в PDF-звітах, як ви його тестували.',
                '<b>Слова:</b> <i>complete</i> (a project, the registration, a code review) vs <i>do / finish</i>; <i>short / shortly / in short / briefly</i>; <i>hard / hardly</i>.',
                '<b>Тест Unit 7:</b> подивилися його разом.'],
        'errors': [('1. it / he / she + -s<br><span class="ua">найчастіша помилка: після it, he, she у дієслова є -s</span>',
                    'It allow to keep track… The application help users… The report include…',
                    'It allows you to keep track… The application helps users… The report includes…'),
                   ('2. Let me / let’s<br><span class="ua">let me = дозвольте мені; let’s = давайте разом</span>', 'Let’s me tell you about…', 'Let me tell you about…'),
                   ('3. your / yourself<br><span class="ua">your = ваш; yourself = сам(і)</span>',
                    'for managing yourself finance · to control finance yourself',
                    'for managing your finances · to keep track of your finances'),
                   ('4. its / it’s<br><span class="ua">its = його (про річ); it’s = it is</span>', 'thanks to it’s user-friendly interface', 'thanks to its user-friendly interface'),
                   ('5. -ly змінює значення<br><span class="ua">shortly = незабаром, а не «коротко»</span>', 'I’ll explain shortly how it works.', 'I’ll explain briefly / in short how it works.'),
                   ('6. Порядок слів у запитанні<br><span class="ua">прийменник іде в кінець</span>', 'For who the application is designed?', 'Who is the application designed for?'),
                   ('7. Колокації<br><span class="ua">слова, які «дружать» між собою</span>',
                    'get skills · control finance · make reports · register',
                    'develop skills · keep track of / manage your finances · generate reports · complete the registration'),
                   ('8. Маленькі слова<br><span class="ua">прийменники та артиклі</span>',
                    'on interviews · for last day · for specified period · start to use it',
                    'at / during interviews · for the past day · for a specified period · start using it'),
                   ('9. be + прикметник<br><span class="ua">ready — це прикметник, тому am / is / are</span>',
                    'I don’t ready. · I even didn’t think about it.',
                    'I’m not ready. · I didn’t even think about it.'),
                   ('10. Пасив <span class="ua">(вивчимо пізніше)</span>',
                    'The application created to develop my skills.',
                    'The application <b>was</b> created to develop my .NET skills. <span class="ua">(застосунок був створений)</span>')],
        'checktip': '<b>Перевірка перед тим, як говорити чи надсилати повідомлення:</b> подивіться на дієслово після <b>it / he / she</b> — чи є <b>-s</b>? <i>It allows, it includes, it helps.</i>',
        'rules': [('1. Фрази для презентації',
                   '<ul><li><b>Початок:</b> Good morning, everyone. My name is … and I’m a … · Thank you for attending. <span class="ua">Дякую, що прийшли.</span></li><li><b>Мета:</b> The aim of '
                   'today’s presentation is to … <span class="ua">Мета сьогоднішньої презентації — …</span></li><li><b>План:</b> First, I’ll tell you about … Then, I’ll explain … Finally, … <span '
                   'class="ua">Спочатку… Потім… Наостанок…</span></li><li><b>Основна частина:</b> So, let’s start with … · Let’s move on to … <span class="ua">Перейдімо до…</span> · We’re based in … '
                   '· We provide …</li><li><b>Онлайн:</b> Let me share my screen. · As you can see on this slide, …</li><li><b>Завершення:</b> So, that’s the end of my presentation. Thank you for '
                   'listening. Does anyone have any questions?</li><li><b>Запитання:</b> That’s a good question. · Go ahead. <span class="ua">Прошу, питайте.</span> · I’ll check and email you. <span '
                   'class="ua">Я перевірю і напишу вам.</span></li></ul>'),
                  ('2. attend vs visit',
                   '<ul><li><b>attend</b> = відвідувати як учасник: attend a meeting / a conference / a lesson.</li><li><b>visit</b> = прийти в гості або подивитися місце: visit a museum, visit my '
                   'parents.</li></ul>'),
                  ('3. complete, do, finish',
                   '<ul><li><b>complete</b> = завершити, і є готовий результат: complete a project / a course / the registration / a code review.</li><li><b>do</b> = робити (сама дія): do a task, do '
                   'homework.</li><li><b>finish</b> = закінчити робити: I finished setting it up (але щось ще може бути не готове).</li><li>Пройти реєстрацію = <b>complete the registration</b>. '
                   'Перейти за посиланням = <b>follow the link</b>.</li></ul>'),
                  ('4. short / shortly / briefly · hard / hardly',
                   '<ul><li><b>short</b> = короткий: a short video. <b>in short / briefly</b> = коротко: I’ll explain briefly.</li><li><b>shortly</b> = незабаром: The meeting will start '
                   'shortly.</li><li><b>hard</b> = наполегливо / важкий: I work hard. It’s a hard task.</li><li><b>hardly</b> = ледве: I hardly work. <span class="ua">Я майже не '
                   'працюю.</span></li></ul>'),
                  ('5. it / he / she + -s',
                   '<ul><li>Після <b>it, he, she</b> (і назви однієї речі: the app) дієслово в Present Simple має <b>-s</b>: <i>The app <b>helps</b> users. It <b>allows</b>… It <b>includes</b>… It '
                   '<b>works</b>.</i></li><li><b>allow</b> + хто + to: <i>It allows <b>you / users</b> to keep track of…</i></li><li>Без «хто»: <i>With this app, <b>you can</b>… / <b>It is possible '
                   'to</b>…</i> <span class="ua">Можна…</span></li></ul>'),
                  ('6. let me / let’s · its / it’s',
                   '<ul><li><b>Let me</b> tell you = дозвольте мені розповісти. <b>Let’s</b> start = давайте почнемо.</li><li><b>its</b> = його / її (про річ): its interface. <b>it’s</b> = it is: '
                   'It’s a web application.</li></ul>'),
                  ('7. Запитання з прийменником',
                   '<p>В англійській прийменник іде в <b>кінець</b> запитання:</p><ul><li><i>Who is it designed <b>for</b>?</i> <span class="ua">Для кого він створений?</span></li><li><i>What is it '
                   '<b>about</b>?</i> <span class="ua">Про що це?</span> · <i>Where are you <b>from</b>?</i> · <i>Who did you work <b>with</b>?</i></li></ul>'),
                  ('8. Маленькі слова',
                   '<ul><li><b>at / during</b> an interview — на співбесіді (не <i>on</i>).</li><li><b>for the past</b> week = за останній тиждень · <b>last</b> week = минулого '
                   'тижня.</li><li><b>start using</b> — природніше, ніж <i>start to use</i>.</li><li><b>since</b> = оскільки, бо: <i>Since it’s a web application, you need to follow the '
                   'link.</i></li><li><b>submit</b> = здати, відправити: <i>I tested it before submitting it.</i></li></ul>'),
                  ('9. Колокації для вашого застосунку',
                   '<ul><li><b>keep track of</b> your finances / your spending — відстежувати фінанси / витрати</li><li><b>keep records of</b> expenses and income — вести облік витрат і '
                   'доходів</li><li><b>generate reports</b> in PDF for a specified period — створювати звіти в PDF за певний період</li><li><b>develop</b> my .NET skills — розвивати навички · '
                   '<b>practical skills</b> · a <b>capstone project</b> — дипломний проєкт</li><li>a <b>user-friendly</b> interface — зручний інтерфейс</li></ul>'),
                  ('10. Вимова',
                   '<ul><li><b>our</b> /aʊə/ — як <i>hour</i>; у швидкому мовленні може звучати як /ɑː/.</li><li><b>a</b> = /ə/ (коротко і слабко); /eɪ/ — тільки назва літери A.</li><li>У швидкому '
                   'мовленні закінчення майже не чути — це нормально. Допомагають субтитри.</li></ul>')],
        'next': '<b>Четвер, 3 грудня, 13:00.</b> До уроку пройдіть <b>тест Unit 7</b> на своїй сторінці (у кожному завданні тільки одна спроба!). На уроці попрацюємо з відео 7.4 (аудіювання: <i>our '
                'product</i>) і розберемо ваш writing із тесту.'}}]
