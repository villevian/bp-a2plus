"""Vocabulary data for Business Partner A2 (per lesson).
Each item: (en, uk, definition, example, collocations). Used by lesson pages (click a word -> card) and the vocab trainer.
"""
VOCAB = [
 ("1.2", "A work plan", [
  ("Meetings", [
   ("budget meeting", "нарада про бюджет", "a meeting about money: how much we can spend", "In the budget meeting we talk about money for the new app.", ["the budget for…", "a small budget"]),
   ("client meeting", "зустріч із клієнтом", "a meeting with a customer", "I have a client meeting on Tuesday morning.", ["meet clients", "a client demo"]),
   ("planning meeting", "нарада з планування", "a meeting to plan the work", "The sprint planning meeting is on Friday.", ["sprint planning", "plan the week"]),
   ("project meeting", "нарада по проєкту", "a meeting about a project", "We have a project meeting every Thursday.", ["a project update"]),
   ("management meeting", "нарада керівництва", "a meeting of managers", "My boss is at a management meeting all day.", ["managers", "the management team"]),
  ]),
  ("Work tasks", [
   ("book a meeting room", "забронювати переговорну", "reserve a room for a meeting", "Can you book a meeting room for Friday?", ["book a room", "book a call"]),
   ("send out the agenda", "розіслати порядок денний", "send the list of topics for a meeting to everyone", "I send out the agenda before the meeting.", ["the agenda for the meeting"]),
   ("create a brief", "створити бриф (опис завдання)", "write a short document: the task and what the client wants", "The designer needs a brief from the client.", ["write a brief", "a design brief"]),
   ("prepare a presentation", "підготувати презентацію", "make slides for a talk", "I prepare a presentation for the client demo.", ["make slides", "give a presentation"]),
   ("get an update", "отримати оновлення (новини)", "ask somebody for new information about their work", "Can I get an update from the QA team?", ["give an update", "a quick update"]),
   ("calculate costs", "розрахувати витрати", "find out how much something will cost", "We calculate costs for the new server.", ["costs", "the price"]),
  ]),
  ("Scheduling", [
   ("Are you available on…?", "Ти вільний / вільна у…?", "a question: do you have time then?", "Are you available on Friday morning?", ["I’m available after lunch."]),
   ("I’m busy then.", "Я тоді зайнятий / зайнята.", "I don’t have time at that time", "Sorry, I’m afraid I’m busy then.", ["I’m not available."]),
   ("How about…?", "Як щодо…?", "a way to suggest a time or a day", "How about Thursday at 2 p.m.?", ["What about…?"]),
   ("Shall we…?", "Давай…? / Може…?", "a polite way to suggest something", "Shall we meet in the meeting room?", ["Let’s…"]),
   ("That’s fine.", "Це підходить.", "yes, it’s OK for me", "Thursday at 2 p.m.? Yes, that’s fine.", ["Sounds good.", "Perfect!"]),
   ("See you then.", "Тоді до зустрічі.", "a way to finish when you agree a time", "OK, Friday at one. See you then.", ["See you on Friday."]),
  ]),
 ]),
 ("1.4", "Talking about people and roles", [
  ("Introductions", [
   ("Do you know …?", "Ти знаєш …? / Ви знайомі?", "a question: have you met this person?", "Maria, do you know Josie?", ["No, I don’t.", "Yes, I do."]),
   ("…, this is …", "…, знайомся, це …", "words to introduce one person to another", "Josie, this is Maria from the Madrid office.", ["Let me introduce …"]),
   ("Nice to meet you.", "Приємно познайомитися.", "what you say when you meet someone for the first time", "Hi, I’m Maria. — Nice to meet you.", ["Nice to meet you, too."]),
   ("Nice to meet you, too.", "Мені теж приємно.", "the answer to ‘Nice to meet you’", "Nice to meet you, Josie. — Nice to meet you, too.", ["Good to meet you, too."]),
  ]),
  ("Asking about roles", [
   ("What do you do?", "Ким ти працюєш?", "a question about somebody’s job", "What do you do, Josie? — I’m an Admin Assistant.", ["What’s your job?"]),
   ("Which department do you work in?", "У якому відділі ти працюєш?", "a question about the part of the company", "Which department do you work in? — I work in Sales.", ["Which team are you in?"]),
   ("Who’s your manager?", "Хто твій керівник?", "a question about your boss", "Who’s your manager? — Oleh. He manages the mobile team.", ["Who do you report to?"]),
   ("Who manages …?", "Хто керує …?", "a subject question: we ask about the person", "Who manages the design team?", ["Oleh manages the design team."]),
   ("Which team does … manage?", "Якою командою керує …?", "an object question: we ask about the team", "Which team does Oleh manage? — He manages the mobile team.", ["What does … do?"]),
  ]),
  ("People and teams", [
   ("manage a team", "керувати командою", "be the boss of a group of people", "Oleh manages a team of eight people.", ["a team lead", "the manager"]),
   ("work with", "працювати з", "do your job together with other people", "I work with the designers and the QA team.", ["work closely with"]),
   ("work in (Sales / IT)", "працювати у (відділі)", "be part of a department", "Iryna works in the design team.", ["work for a company"]),
   ("visit clients", "відвідувати клієнтів", "go to see customers", "I visit clients and work with the local sales teams.", ["meet clients"]),
   ("office facilities", "господарська служба офісу", "the team that looks after the office: rooms, desks, kitchen", "Josie works in office facilities.", ["Office Manager"]),
   ("product manager", "продакт-менеджер", "a person who decides what the product does", "Our product manager plans new features.", ["project manager"]),
   ("QA engineer", "тестувальник / QA-інженер", "a person who tests the product and finds bugs", "Sofiia is a QA engineer. She tests new features.", ["test new features", "find bugs"]),
  ]),
 ]),
 ("7.2", "Services and subscriptions", [
  ("Fees", [
   ("fee", "плата, збір", "money you pay for a service", "What is the fee for this course?", ["pay a fee", "charge a fee", "a small / high fee", "the fee includes …"]),
   ("charge a fee", "стягувати плату", "ask someone to pay money for a service", "The agency charges a fee of €40 an hour.", ["charge (someone) €10", "charge for delivery", "free of charge"]),
   ("pay a fee", "платити (збір, внесок)", "give money for a service", "You can pay the fee after the project.", ["pay monthly / yearly", "pay by card", "pay in advance"]),
   ("the fee includes …", "у вартість входить …", "you pay a fee and you get these things", "The fee includes all videos and a certificate.", ["include everything", "VAT included", "not included"]),
   ("fixed fee", "фіксована плата", "an amount of money that does not change", "Our studio charges a fixed fee of €1,500 for a landing page.", ["for a fixed fee", "a fixed price", "a fixed monthly fee"]),
   ("monthly fee", "щомісячна плата", "money you pay every month", "The AI tool has a monthly fee of €18.", ["pay a monthly fee", "a low monthly fee", "per user per month"]),
   ("annual fee", "річна плата", "money you pay once a year", "The annual fee went up from A$109 to A$159.", ["pay an annual fee", "an annual plan", "billed annually"]),
   ("additional fee", "додаткова плата", "some extra money you pay for something more", "There is an additional fee for extra storage.", ["for an additional fee", "extra cost", "at no additional cost"]),
   ("administration fee", "адміністративний збір", "money for paperwork or for managing your account", "My bank app charges a €3 administration fee every month.", ["an admin fee", "a one-time administration fee"]),
   ("booking fee", "збір за бронювання", "money you pay to the company that books something for you (tickets, hotels)", "The website charges a €12 booking fee for every ticket.", ["a booking fee per ticket", "no booking fee", "book online"]),
   ("cancellation fee", "плата за скасування", "money you pay when you cancel a plan or a booking", "My gym has a €50 cancellation fee.", ["no cancellation fee", "cancel for free", "cancel within 14 days"]),
  ]),
  ("Hidden fees", [
   ("hidden fee", "прихована плата", "a fee that the company does not show clearly", "I hate hidden fees — show me the real price!", ["hide a fee", "hidden costs", "no hidden fees"]),
   ("early termination fee", "плата за дострокове розірвання", "money you pay if you end a contract or plan before the end", "To cancel early, I had to pay an early termination fee.", ["end a contract early", "terminate a plan", "an ETF"]),
   ("the small print", "дрібний шрифт (умови)", "important information in small letters that people often don't read", "The fee was in the small print.", ["read the small print", "check the terms and conditions"]),
   ("sign up for", "підписатися на, зареєструватися", "start a plan, a subscription or a service", "I signed up for Prime by mistake.", ["sign up for a plan", "sign up for a free trial", "sign up online"]),
   ("cancel a subscription", "скасувати підписку", "stop a subscription so you don't pay any more", "I tried to cancel my subscription, but it was very difficult.", ["cancel online", "cancel any time", "cancel in two clicks"]),
   ("annual plan, paid monthly", "річний план із щомісячною оплатою", "you pay every month, but you promise to stay for a year", "It looked like a monthly plan, but it was an annual plan, paid monthly.", ["a monthly plan", "an annual plan", "billed monthly"]),
   ("price increase", "підвищення ціни", "when the price goes up", "After the price increase, the plan cost 45% more.", ["a big / small price increase", "the price goes up", "raise the price"]),
   ("get a refund", "отримати повернення коштів", "get your money back", "Some customers get a refund of up to $51.", ["ask for a refund", "a full refund", "give a refund"]),
   ("free trial", "безкоштовний пробний період", "you can use a product for free for a short time", "The app has a 7-day free trial.", ["start a free trial", "a 14-day free trial", "after the free trial"]),
  ]),
  ("Services", [
   ("cloud storage", "хмарне сховище", "space on the internet for your files", "My plan includes 1 TB of cloud storage.", ["store files in the cloud", "extra storage"]),
   ("design software", "програма для дизайну", "a program for making pictures, layouts and app screens", "Photoshop is design software.", ["use design software", "a design tool"]),
   ("AI assistant", "ШІ-асистент", "a program that answers questions and helps you with tasks", "Copilot is an AI assistant in Word and Excel.", ["use an AI assistant", "ask the AI assistant"]),
   ("recruitment agency", "кадрове агентство", "a company that finds new workers for other companies", "We use a recruitment agency to find developers.", ["work with an agency", "hire through an agency"]),
   ("background check", "перевірка кандидата", "a check of a person's job history and other information", "The agency does background checks on candidates.", ["do a background check", "run a check"]),
   ("guarantee", "гарантія", "a promise from a company that something will be OK", "They offer a six-month guarantee on candidates.", ["a money-back guarantee", "a three-month guarantee"]),
  ]),
 ]),
 ("7.3", "The best providers", [
  ("Providers", [
   ("mobile operator", "мобільний оператор", "a company that gives you a phone number, calls and mobile internet", "Kyivstar is the biggest mobile operator in Ukraine.", ["choose a mobile operator", "change your operator", "a mobile phone contract"]),
   ("internet provider", "інтернет-провайдер", "a company that gives you internet at home or in the office", "Our internet provider is very reliable.", ["home internet", "change your internet provider"]),
   ("energy provider", "постачальник електроенергії", "a company that sells electricity or gas", "We changed our energy provider to save money.", ["electricity", "an energy bill"]),
   ("service provider", "постачальник послуг", "a company that provides a service to other companies or people", "We need a new service provider for office cleaning.", ["choose a service provider", "the best provider"]),
   ("eSIM", "eSIM (електронна SIM-картка)", "a SIM card inside the phone — no plastic card", "The company gives every new employee an eSIM.", ["activate an eSIM", "a corporate eSIM"]),
   ("business plan / tariff", "бізнес-тариф", "a price plan for companies, not for one person", "The business tariff includes 50 GB of mobile internet.", ["a corporate tariff", "a business plan for 25 users"]),
  ]),
  ("What is important?", [
   ("network coverage", "покриття мережі", "where your phone works: in cities, villages, the metro", "SkyMobile has the best network coverage — it works everywhere.", ["good / bad coverage", "coverage in the metro"]),
   ("download speed", "швидкість завантаження", "how fast you get files and pages from the internet", "LineUp has the fastest download speed.", ["upload speed", "fast / slow internet", "Mbps"]),
   ("value for money", "співвідношення ціни та якості", "you get a lot for the price you pay", "Volt is the best value for money.", ["good / bad value for money", "the worst value for money"]),
   ("service reliability", "надійність сервісу", "the service works every day without problems", "Service reliability is the most important thing for us.", ["a reliable service", "the most reliable provider"]),
   ("staff knowledge", "знання персоналу", "how much the support team knows", "Their support staff are the most knowledgeable.", ["knowledgeable staff", "friendly staff"]),
   ("problem solving", "вирішення проблем", "how well and how fast a company fixes your problem", "Problem solving is their worst area.", ["solve a problem", "fix a problem quickly"]),
   ("satisfied customers", "задоволені клієнти", "customers who are happy with the service", "Volt has the most satisfied customers.", ["customer satisfaction", "a customer survey"]),
   ("quality of communication", "якість комунікації", "how clear and fast a company talks to you", "The quality of communication is very good.", ["clear communication", "answer quickly"]),
   ("easy to access", "легкий доступ", "it is easy to contact the company or use the service", "Their support is easy to access — in a chat, 24/7.", ["easy to contact", "24/7 support"]),
  ]),
  ("Superlatives", [
   ("the best", "найкращий", "superlative of good", "SkyMobile has the best coverage.", ["the best value", "the best service"]),
   ("the worst", "найгірший", "superlative of bad", "LineUp has the worst support.", ["the worst problem solving"]),
   ("the fastest", "найшвидший", "superlative of fast", "Which operator has the fastest internet?", ["the fastest download speed"]),
   ("the cheapest", "найдешевший", "superlative of cheap", "Volt is the cheapest operator.", ["the cheapest plan"]),
   ("the most reliable", "найнадійніший", "superlative of reliable", "SkyMobile is the most reliable provider.", ["the most reliable service"]),
   ("the longest wait", "найдовше очікування", "you wait more time than with other companies", "LineUp has the longest wait for support.", ["wait for support", "a long wait"]),
   ("the highest / the lowest", "найвищий / найнижчий", "superlatives of high and low", "Volt has the lowest prices and the highest number of satisfied customers.", ["the highest prices", "the lowest price"]),
  ]),
  ("Email phrases", [
   ("Please find attached …", "У вкладенні …", "you send a file with the email", "Please find attached the survey results.", ["Please find attached a copy of …"]),
   ("Please find a summary below.", "Нижче — короткий підсумок.", "the main information is in the email, under this line", "We compared three operators. Please find a summary below.", ["a short summary"]),
   ("If you have any questions, please let me know.", "Якщо будуть питання — дайте знати.", "a polite way to offer more help", "If you have any questions, please let me know.", ["Let me know if …"]),
   ("Best regards,", "З повагою,", "a way to end a business email", "Best regards, Iryna", ["Kind regards,"]),
  ]),
 ]),
 ("7.4", "Work skills: Presentations", [
  ("Presentation words", [
   ("give a presentation", "робити презентацію", "speak to a group about a topic, often with slides", "I give a presentation to clients every month.", ["give / do a presentation", "attend a presentation"]),
   ("attend", "бути присутнім, відвідати", "to be at an event or a meeting", "Thank you for attending this presentation.", ["attend a meeting", "attend a demo"]),
   ("potential customers", "потенційні клієнти", "people who may buy from you in the future", "We present our product to potential customers.", ["find potential customers", "new customers"]),
   ("the aim", "мета", "what you want to do or get", "The aim of today’s presentation is to introduce our company.", ["the aim of the meeting", "the main aim"]),
   ("a session", "частина зустрічі, сесія", "a part of a meeting or an event", "We’ll have a question and answer session at the end.", ["a Q&A session", "a training session"]),
   ("e-commerce", "електронна комерція", "buying and selling online", "They are the biggest provider of e-commerce services in Europe.", ["an e-commerce website", "e-commerce services"]),
   ("a provider", "постачальник, провайдер", "a company that gives a product or a service", "We are the biggest provider of payment systems.", ["a service provider", "the biggest provider"]),
   ("a range of", "низка, різні види", "many different types of something", "We provide a range of products and services.", ["a wide range of", "a range of tools"]),
   ("a payment system", "платіжна система", "a way to pay online", "We created a secure payment system.", ["a secure payment system", "online payments"]),
   ("a database", "база даних", "a collection of digital data", "We store customer details in a secure database.", ["store data in a database"]),
   ("share my screen", "поділитися екраном", "show your screen to people on a video call", "Let me share my screen.", ["Can you see my screen?", "stop sharing"]),
  ]),
  ("Presenting: phrases", [
   ("Good morning, everyone.", "Доброго ранку всім.", "start the presentation", "Good morning, everyone. I’m Pavlo, a project manager at PixelForge.", ["Good afternoon, everyone."]),
   ("Thank you for attending.", "Дякую, що прийшли.", "thank the audience", "Thank you for attending this presentation.", ["Thank you for joining this call."]),
   ("The aim of today’s presentation is to …", "Мета сьогоднішньої презентації — …", "say why you are presenting", "The aim of today’s presentation is to introduce our services.", ["The aim of this demo is to …"]),
   ("First, … Then, … Finally, …", "Спочатку… Потім… Наприкінці…", "give the plan of the presentation", "First, I’ll tell you about the company. Then I’ll show you the product. Finally, we’ll have questions.", ["First, I’ll …", "Then, I’ll …"]),
   ("So, let’s start with …", "Отже, почнімо з …", "begin the main part", "So, let’s start with more information about the company.", ["Let’s begin with …"]),
   ("Let’s move on to …", "Перейдімо до …", "go to the next part", "Let’s move on to our products and services.", ["Now let’s talk about …"]),
   ("We’re based in …", "Ми знаходимося в …", "say where your company is", "We’re based in Lviv, in Ukraine.", ["Our main office is in …"]),
   ("We provide …", "Ми надаємо …", "say what your company offers", "We provide websites, online shops and payment systems.", ["We offer …", "We can build …"]),
   ("That’s the end of my presentation.", "На цьому моя презентація завершується.", "finish the presentation", "So, that’s the end of my presentation. Thank you for listening.", ["Thank you for listening."]),
   ("Does anyone have any questions?", "Чи є запитання?", "invite questions", "Does anyone have any questions?", ["Are there any questions?"]),
  ]),
 ]),
]

def lesson(num):
    for n, t, groups in VOCAB:
        if n == num:
            return t, groups
    raise KeyError(num)
