"""B2+ 1.1 Research in tech — in-class lesson page (mint theme).
Reuses the CSS of the A2+ 1.1 lesson page, recoloured.
Usage: python3 build_b2p_lesson_1-1.py ../lessons/1-1/all/lesson.html OUT.html
"""
import json, sys, re

SRC, OUT = sys.argv[1], sys.argv[2]
src = open(SRC).read()
css = src[src.index("<style>") + 7:src.index("</style>")]
MINT, MINT2 = "#2f9a74", "#dcf0e6"
css = (css.replace("--coral:#3fa9ad", "--coral:" + MINT)
          .replace("#e6f4f4", MINT2)
          .replace("linear-gradient(120deg,var(--pur),var(--mag))", "linear-gradient(120deg,#1f7d5c,#4fb58c)")
          .replace("#2a7fa8", "#1f6f8b"))
css += ".outc{display:flex;align-items:center;gap:14px;background:%s;margin:0;padding:10px 22px;font-size:15px}nav button{min-width:46px;font-size:17px}.outc b{background:%s;color:#fff;padding:4px 10px;border-radius:4px;font-weight:600;font-size:13px}" % (MINT2, MINT)
css += ".mine.q input{max-width:none}.tip{font-size:14px;color:#4d4d4f;background:#f6f5f1;border:1px solid #e3e1da;border-radius:4px;padding:8px 12px;margin:6px 0 14px}"

css += """
.vbox{max-width:980px;margin:12px auto 0;padding:0 22px}
.vbox details{border:1.5px solid var(--coral);border-radius:6px;background:#fff}
.vbox summary{cursor:pointer;padding:9px 14px;font-weight:600;color:var(--coral);list-style:none}
.vbox summary::-webkit-details-marker{display:none}
.vbox .in{padding:0 14px 12px}
.vbox h4{margin:10px 0 6px;font-weight:600;font-size:14px;color:#4d4d4f}
.vbox .vocab{margin-bottom:6px}
.vbox .vocab.g span{background:#fdf7e6}.map{max-width:760px;font-size:14.5px}.map td:first-child{width:28%}
.box{display:inline-flex;flex-wrap:wrap;gap:10px;border:1.5px solid #a7a9ac;padding:8px 14px;margin:4px 0 14px;font-size:16px}
.gap{font:inherit;font-size:16px;width:130px;padding:3px 6px;border:none;border-bottom:2px solid #a7a9ac;background:#fafafa;margin:0 3px}
.gap.ok,.sel.ok{border-color:var(--green);background:var(--gbg)}.gap.no,.sel.no{border-color:#d6322f;background:var(--rbg)}
ol.ex{padding-left:22px;margin:4px 0 10px;font-size:16.5px;line-height:1.9}
ol.ex li{padding-left:4px}
.tfx button,.opt button,.cls button{font:inherit;font-size:14px;border:1.5px solid #a7a9ac;background:#fff;border-radius:16px;padding:3px 12px;margin:0 3px 0 0;cursor:pointer}
.tfx button.ok,.opt button.ok,.cls button.ok{background:var(--green);border-color:var(--green);color:#fff}
.tfx button.no,.opt button.no,.cls button.no{background:#d6322f;border-color:#d6322f;color:#fff}
.fb{display:block;font-size:14.5px;color:#1f6f8b;font-style:italic;line-height:1.4;margin:2px 0 4px}
.match{display:grid;grid-template-columns:200px 1fr;gap:8px 14px;align-items:center;font-size:16px;max-width:900px}
.match b{font-weight:500}
.sel{font:inherit;font-size:15px;padding:5px 6px;border:1.5px solid #a7a9ac;border-radius:4px;max-width:100%;background:#fff}
.defs{columns:2;column-gap:28px;font-size:15px;line-height:1.45;margin:0 0 14px;padding:10px 14px;background:var(--lg)}
.defs div{break-inside:avoid;margin-bottom:5px}
.cls{display:grid;grid-template-columns:200px 1fr;gap:6px 14px;align-items:center;font-size:16px;max-width:760px}
.pt{font-size:15px;color:var(--grey);margin-left:8px}
textarea.list{font:inherit;font-size:16px;width:100%;max-width:640px;height:110px;padding:8px 10px;border:1px solid #c9cacc;border-radius:4px}
.sa{background:var(--lg);padding:12px 16px;border-left:5px solid var(--coral);font-size:15.5px;line-height:1.5;display:none;margin-top:10px}
.sa.show{display:block}
.bsec{font-weight:600;font-size:20px;color:#77787b;margin:4px 0 12px}.bsec.v{color:var(--mag)}.bsec .sub{color:var(--ink);font-weight:500;font-size:18px;margin-left:8px}
.vsw{display:inline-flex;border:1.5px solid var(--mag);border-radius:20px;overflow:hidden;margin:0 0 12px 0}
.vsw button{font:inherit;font-weight:500;border:0;background:#fff;color:var(--mag);padding:6px 16px;cursor:pointer}.vsw button.on{background:var(--mag);color:#fff}
.vB{display:none}body.vb .vB{display:block}body.vb .vA{display:none}
.vt{background:#fbeef5;border-left:5px solid var(--mag);padding:10px 14px;margin:0 0 14px}.vt b{display:block;font-size:22px;font-weight:500;margin-bottom:2px}.vt span{font-size:14px;color:#4d4d4f}.vt a{color:var(--mag)}
.pl{font-size:12.5px;color:var(--mag);font-weight:600;margin:6px 0 3px}.lf{display:flex;flex-wrap:wrap;gap:5px;align-items:center;margin:0 0 8px;font-size:14px}.lf b{font-weight:600;color:var(--mag);margin-right:4px}.lf span{background:#fbeef5;border:1px solid #f0c6dc;border-radius:12px;padding:2px 9px}.frag{margin:0 0 22px}.ytl{font-size:14px;color:#fff;background:var(--mag);border-radius:12px;padding:2px 10px;text-decoration:none;margin-left:6px}.fh{font-size:16px;margin:0 0 8px}.fh b{color:var(--mag)}.tc{color:var(--grey)}
.yt{position:relative;width:100%;max-width:640px;aspect-ratio:16/9;margin:0 0 8px}.yt iframe{position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:4px}
button.mini{font:inherit;font-size:12.5px;border:1px solid var(--coral);color:var(--coral);background:#fff;border-radius:12px;padding:1px 9px;cursor:pointer;margin-left:6px}
.sa.fa{padding:6px 12px;margin:4px 0 2px;font-size:15px;line-height:1.4}

.subnav{display:flex;gap:6px;margin:0 0 14px}.subnav button{font:inherit;font-weight:600;border:1.5px solid var(--coral);background:#fff;color:var(--coral);padding:5px 14px;border-radius:6px;cursor:pointer}.subnav button.on{background:var(--coral);color:#fff}
.sp10{display:none}.sp10.on{display:block}
table.form{border-collapse:collapse;width:100%;max-width:960px;font-size:15px;background:#fff;margin:4px 0 8px}
table.form th,table.form td{border:1px solid #c9cacc;padding:6px 8px;vertical-align:top;text-align:left}
table.form th{background:var(--lg);font-weight:600}
table.form input,table.form textarea{font:inherit;font-size:15px;width:100%;border:0;padding:4px;background:transparent;resize:vertical}
table.form input.hd{font-weight:600}
table.form td.lab{width:32%;background:#fafafa}
table.form .q{color:#4d4d4f;font-size:13.5px}
table.form .w{font-size:13px;color:var(--coral);margin-top:4px}
table.sv td:first-child{width:30px;text-align:center}table.sv select{width:100%}
.use2{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:6px 0 10px}
.use2 button{font:inherit;font-size:14px;background:#fff;border:1.5px solid var(--coral);border-radius:16px;padding:3px 11px;cursor:pointer;color:var(--ink)}
.use2 button.on{background:var(--coral);color:#fff}.use2 button.on::before{content:"✓ "}
.bad{color:#b3261e;text-decoration:line-through;text-decoration-color:#e8a8a3}
input.fixin{font:inherit;font-size:15px;width:min(560px,100%);padding:5px 8px;border:1px solid #c9cacc;border-radius:4px;margin-top:4px}
details.tch{border:1px dashed var(--gold);border-radius:6px;padding:8px 12px;margin:10px 0;background:#fffcf3}details.tch summary{cursor:pointer;font-weight:600;color:#9a6b00}
details.tch .cats{grid-template-columns:repeat(3,1fr);margin-top:10px}details.tch .cats div{border-top-color:var(--gold);background:#fdf7e6}
.bingo{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;max-width:640px}
.bingo button{font:inherit;font-size:14.5px;min-height:64px;border:1.5px solid var(--mag);background:#fff;border-radius:6px;cursor:pointer;padding:6px}
.bingo button.on{background:var(--mag);color:#fff}
.fbk{display:grid;grid-template-columns:1fr 1fr;gap:6px 18px;max-width:820px;font-size:15.5px}.fbk label{cursor:pointer}
@media(max-width:700px){.bingo,.fbk{grid-template-columns:1fr 1fr}details.tch .cats{grid-template-columns:1fr}}
@media(max-width:700px){.match,.cls{grid-template-columns:1fr}.defs{columns:1}}
"""

VOC_BOOK = ["online surveys", "focus group", "customer satisfaction", "in-depth interviews", "desk research",
            "launch a product", "target audience", "sample size", "primary research", "secondary research"]
VOC_7 = ["quantitative", "qualitative", "product tester", "impact", "respondent", "gauge", "researcher",
         "gather", "viable", "data analysis"]
VOC_UP = ["A/B test", "churn rate", "user interview", "usability test", "insight", "synthesis", "NPS", "MVP", "product-market fit", "early adopter", "beta tester", "think aloud"]

D = {
 "w": [
  "Why do you think companies need market research?",
  "Have you ever completed a market research survey — after a flight, a hotel stay, an app update? What was it about?",
  "What kind of information do companies try to get about their products and the people who use them?",
  "Think of an app you deleted recently. Why did you delete it? Did the company ever ask you why?",
  "Do you leave ratings or reviews? When and why — or why not?",
  "How does your team find out if a new feature or change was a success?",
  "If you could ask your users or clients just one question, what would it be?",
  "Who in your company actually talks to users or clients? Is it enough?"],
 "wp": [
  "“If I had asked people what they wanted, they would have said faster horses.” Is user research overrated?",
  "Some teams now let AI summarise hundreds of user interviews in minutes. What could go wrong?",
  "A survey says 80% of users ‘love’ a new feature, but almost nobody uses it. How is that possible?",
  "Who should talk to users in a tech company: researchers, PMs, designers or engineers? Why?",
  "Data or gut feeling: what usually decides things in your team?",
  "Do customers really know what they want — or only what they don’t want?",
  "Data shows what people do, not why they do it. Can numbers ever tell you the truth about people?",
  "Is it ethical for apps to collect so much data about users, even if it makes the product better?",
  "Should a company listen to its users, or build something bold that nobody asked for? Think of the iPhone or ChatGPT.",
  "Will AI ‘synthetic users’ ever replace talking to real people? Would you trust research done that way?"],
 "p": [
  ["Why do users cancel their subscription after the first month?", "In-depth user interviews — qualitative, primary. You need the ‘why’."],
  ["Which sign-up button gets more clicks: ‘Start free’ or ‘Get started’?", "A/B test — quantitative, primary."],
  ["How big is the market for project-management tools in Germany?", "Desk research: industry reports, statistics — secondary, quantitative."],
  ["Can new users set up their first project without help?", "Usability test: watch 5 users try — qualitative."],
  ["How satisfied are our 20,000 customers with support?", "Online survey with rating questions / NPS — quantitative."],
  ["What do competitors offer in their premium plans?", "Desk research: competitors’ websites, reviews — secondary."],
  ["Users leave 1-star reviews after the update. What exactly annoys them?", "Analyse the reviews (AI can group them by theme), then a few follow-up interviews."]],
 "bp": [
  ["showing two versions of a screen to different users to see which works better", "A/B test", "We ran an A/B test on the pricing page."],
  ["the percentage of users who stop using a product", "churn rate", "Our churn rate doubled after the price change."],
  ["a one-to-one conversation to understand a user’s problems", "user interview", "I did five user interviews this week."],
  ["watching users try to complete tasks with your product", "usability test", "The usability test showed nobody could find ‘Export’."],
  ["a deep understanding of why users behave in a certain way", "insight", "The key insight: people don’t trust auto-save."],
  ["combining findings from many interviews into key themes", "synthesis", "AI can speed up synthesis, but check the quotes."],
  ["a score showing how likely users are to recommend a product", "NPS (Net Promoter Score)", "Our NPS went from 20 to 35."],
  ["a simple first version built to test an idea", "MVP (minimum viable product)", "We tested the idea with an MVP in two weeks."]],
 "op": [
  ["___ research", "carry out / conduct / commission / outsource"],
  ["___ data", "gather / collect / analyse / interpret"],
  ["___ a survey", "design / run / send out / fill in / complete"],
  ["___ feedback", "get / collect / act on / ignore"],
  ["___ a product", "launch / test / roll out / pull"],
  ["___ the impact", "gauge / measure / assess"]],
"ch": [
  ["“Is that hard data, or just compliments?”", ""],
  ["“Five people? That’s not a sample size.”", ""],
  ["“Aren’t you focusing on features instead of problems?”", ""],
  ["“Why should we pay to solve this? Is it really a burning problem?”", ""],
  ["“Who’s your target audience, exactly?”", ""],
  ["“Can’t AI just do this research for us?”", ""],
  ["“Our competitor is formidable. Why would users move off their tool?”", ""]],
 "pp": [
  ["You have one week and no budget. Find out why trial users don’t upgrade.", "Make a plan: method, sample, what you’ll ask, how you’ll report it."],
  ["Your CEO wants to launch in the US next quarter. What do you research first — and how?", ""],
  ["Analytics says users love feature X, but the sales team says clients hate it. How do you find out the truth?", ""],
  ["Your manager says: “Just ask ChatGPT what our users want.” Respond.", "Agree with part of it, then explain the limits."],
  ["A focus group of 8 people hated the new design. Should you cancel the launch?", "Think about sample size and who was in the group."]],
}

VA = dict(id="z1iF1c8w5Lg", title="How To Talk To Users | Startup School", who="Gustaf Alströmer, Y Combinator · 2022", slogan="Best founders learn from their users")
VB = dict(id="MT4Ig2uqjTc", title="How to Talk to Users", who="Eric Migicovsky, Y Combinator · 2019", slogan="Write code. Talk to users.")
FRAG = {
 "A": [
  ("00:42–03:23", 42, 203, "Why the best founders talk to users", [
    ("When do great founders start talking to users?", "Before they even have a product — and they keep learning from users throughout the life of the company."),
    ("Why do users and customers “keep you honest”?", "They are the only stakeholders who actually pay you, so they will tell you the truth."),
    ("Who are the only stakeholders who actually pay the company?", "Users and customers.")]),
  ("05:58–09:42", 358, 582, "How to interview", [
    ("What is the best format for a user interview?", "A video or phone call (or in person)."),
    ("Why shouldn’t you pitch your idea at the start?", "You’ll get polite reactions to your idea instead of real information about the user’s problems."),
    ("What is your role in the interview?", "To listen, not to talk — and to ask open-ended follow-up questions.")]),
  ("09:42–17:04", 582, 1024, "Questions to ask and to avoid · testing a prototype", [
    ("Which types of questions should you avoid?", "Yes/no questions, “Would you use this?” and “Which features do you want?”"),
    ("What is the “one big danger” during interviews?", "Focusing on features instead of problems."),
    ("What does he mean by “good problems, bad solutions”?", "Users know their problems well, but their ideas for solutions are often bad. Finding the solution is your job."),
    ("How can you tell that a problem is valuable?", "People already pay for solutions to it; free tools like spreadsheets aren’t strong competitors; the audience is easy to sell to."),
    ("What should you do while a user clicks through your prototype?", "Watch without giving instructions and ask them to think aloud."),
    ("How can you keep interviewees involved after the research?", "For example, in a shared group chat: share your progress and make them feel special.")])],
 "B": [
  ("00:27–02:43", 27, 163, "A direct connection to users", [
    ("What do the best founders do throughout the life of their company?", "They maintain a direct connection to their users."),
    ("What are the two things founders should do, according to the YC motto?", "Write code and talk to users.")]),
  ("02:43–05:56", 163, 356, "Three common mistakes", [
    ("What are the three common mistakes?", "Talking about your idea instead of the user’s life; asking about hypotheticals instead of specifics; talking instead of listening."),
    ("Why are hypothetical questions dangerous?", "People are too optimistic about the future. Their answers don’t show what they will actually do.")]),
  ("05:56–14:16", 356, 856, "Five great questions", [
    ("What are the five questions?", "What’s the hardest part about…? When was the last time you encountered…? Why was it hard? What have you done to solve it? What don’t you love about the solutions you’ve tried?"),
    ("Which question helps you find out if the problem is real?", "“What have you done to solve it?” If they haven’t tried anything, the problem may not be painful enough."),
    ("Why does he ask about the last time, not “usually”?", "A specific real event gives you facts; “usually” gives you general and often inaccurate answers.")])],
}
TFA = [
 ("Only very young start-ups need to talk to users.", False, "The best founders learn from their users throughout the life of the company."),
 ("You can start with people you know and former colleagues.", True, "Your network, former colleagues and communities like LinkedIn, Slack or Discord are good places to start."),
 ("Interviews work best by email or online forms.", False, "Use video or phone calls."),
 ("It’s a good idea to pitch your idea at the start of an interview.", False, "Don’t pitch early. Listen more than you talk."),
 ("“Would you use this?” is a useful interview question.", False, "Avoid yes/no and hypothetical questions. Focus on problems, not features."),
 ("If people already pay for solutions to a problem, the problem is probably valuable.", True, "Paying for solutions is a sign that the problem matters."),
]
TFB = [
 ("As a company grows, founders should leave user conversations to the sales team.", False, "The best founders keep a direct connection to their users throughout the life of the company."),
 ("His main advice is: write code and talk to users.", True, "That is the YC motto he quotes."),
 ("You should ask users about things that have already happened, not hypotheticals.", True, "Specifics from the past give you better information."),
 ("In an interview you should talk more than the user, so they understand your product.", False, "Listen, don’t talk — and take notes."),
 ("One of his five questions is “What’s the hardest part about doing this?”", True, "It’s the first of the five questions."),
 ("Compliments from users are useful data.", False, "Compliments and hypotheticals are bad data — discard them."),
]
VOC_PARTS = {
 "A": [
  ["throughout the lifetime of the company", "keep you honest", "figure out who to talk to", "reach out to", "don’t be afraid of rejection", "outside your personal circles", "build personal connections with"],
  ["feel comfortable", "open up", "open-ended questions", "take notes", "bias someone’s answers", "listen, not talk", "dive deep into", "derail the interview", "concrete and real examples"],
  ["focus on features instead of problems", "over-intellectualise", "bucket ideas into categories", "be in the space", "a formidable competitor", "move someone off (a tool)", "notoriously difficult", "open to trying new things", "click through a prototype", "keep interviewees involved", "make them feel special"]],
 "B": [
  ["maintain a direct connection", "at all different stages", "outsource the research", "the go-between", "people skills", "easier said than done", "one of the critical factors", "at the core"],
  ["pitch your idea", "sell someone on something", "in the first place", "talk about hypotheticals", "company-changing decisions", "hard data"],
  ["the hardest part about …", "put yourself back in the position of …", "pain points", "on a regular basis", "warrant solving", "end up duplicating work", "get at the root of", "a burning problem", "roll out a solution", "feature set"]],
}
VOC_VA = [w for part in VOC_PARTS["A"] for w in part]
VOC_VB = [w for part in VOC_PARTS["B"] for w in part]

# Ex 4: true/false (statement, answer, correction)
TF = [
 ("Companies use market research for new products and services, and for existing ones too.", True, "Research helps launch new products and also improve existing ones: performance, communication, customer satisfaction."),
 ("The company that needs the research usually does it itself.", False, "Some companies have in-house research teams, others outsource projects to specialist companies."),
 ("Surveys, focus groups and in-depth interviews are ways of collecting new data from people.", True, "These are methods of primary research."),
 ("Companies use focus groups when they want information from a large number of people.", False, "Surveys reach large numbers of people. Focus groups bring together a small number of carefully selected people."),
 ("Some small businesses make their sample size bigger to make research cheaper.", False, "To make research more affordable, they reduce the sample size."),
 ("Both primary and secondary research help companies plan and build future strategy.", True, "The key is to plan carefully and keep research relevant, so the insights can shape strategy."),
]
# Ex 6A
GAPS = [
 ("These days most companies collect feedback through", "surveys.", "online"),
 ("", "groups are small, but they can help predict how target users will react.", "focus"),
 ("A rating pop-up in an app can tell you about the level of", "satisfaction.", "customer"),
 ("One method of primary research is to hold", "interviews with potential users.", "in-depth"),
 ("Secondary research is also called", "research because it uses data that already exists.", "desk"),
 ("Checking what competitors are doing is useful before you", "a product.", "launch"),
 ("Research helps you define your", "audience and decide how to communicate with them.", "target"),
 ("To make research cheaper, a start-up can reduce the", "size.", "sample"),
]
# Ex 6B
CLS = [("online surveys", "adjective + noun"), ("focus groups", "noun + noun"), ("customer satisfaction", "noun + noun"),
       ("in-depth interviews", "adjective + noun"), ("desk research", "noun + noun"), ("launch a product", "verb + noun"),
       ("target audience", "noun + noun"), ("sample size", "noun + noun")]
# Ex 7
DEFS = [
 ("a", "to measure how people feel about something, or the effect something is likely to have on them"),
 ("b", "realistic, and therefore likely to succeed"),
 ("c", "a person who tries something new to find out how well it works"),
 ("d", "a person whose job is to study a subject and find out new things about it"),
 ("e", "connected with how good something is, not how much or how many"),
 ("f", "the effect that an event or situation has on someone or something"),
 ("g", "connected with research whose results can be shown as numbers or percentages"),
 ("h", "a person who answers a set of questions, especially in a survey"),
 ("i", "examining information carefully in order to understand it better"),
 ("j", "to collect something over a period of time"),
]
MATCH = [("quantitative", "g"), ("product tester", "c"), ("impact", "f"), ("respondent", "h"), ("gauge", "a"),
         ("researcher", "d"), ("qualitative", "e"), ("gather", "j"), ("viable", "b"), ("data analysis", "i")]
# Ex 8
OPT = [
 ("<u>Qualitative research</u> gives you", ["lots of numbers about a product", "information about why people like or dislike a product"], 1, "."),
 ("<u>Primary research</u> means", ["collecting new data", "using data that already exists"], 0, "."),
 ("A company can measure <u>customer satisfaction</u> by", ["using research tools such as surveys and ratings", "building the product"], 0, "."),
 ("A <u>viable</u> product", ["has", "doesn’t have"], 0, " a good chance of success."),
 ("The <u>sample size</u> is the number of", ["questions", "people"], 1, " you need to get reliable information."),
 ("To <u>gauge</u> how users may react to a new feature, you can", ["watch their reactions to a prototype", "ask them if they have already bought it"], 0, "."),
]

PROFILE = [("Attract", "How does the brand attract customers? What does it offer them?", ["target audience", "launch a product"]),
           ("Promise", "What does the brand promise to do?", ["customer satisfaction", "viable"]),
           ("Visibility", "What makes it visible or memorable?", ["impact", "a formidable competitor"]),
           ("Ideal customer", "Who is the ideal customer for the brand?", ["pain points", "early adopter", "beta tester"])]
USE_A = ["target audience", "launch a product", "customer satisfaction", "viable", "impact", "a formidable competitor", "pain points", "early adopter", "beta tester", "gauge"]
FIX = [("Would you use an app that summarises your meetings?", "Tell me about the last meeting you had to summarise. How did you do it?"),
       ("Do you like our idea?", "What’s the hardest part about … at the moment?"),
       ("Which features do you want?", "What have you tried so far to solve this? What don’t you love about it?"),
       ("You’d pay $10 a month for this, wouldn’t you?", "What are you paying for tools like this right now? (Careful: a question tag can bias their answer!)")]
PERSONAS = [("Megan", "Product manager at a US SaaS company, Austin", "Spends every Friday afternoon collecting status updates from Jira, Slack, Notion and email for her VP. The data is always out of date by Monday. Tried Notion templates and Zapier — “they broke after two weeks.”"),
            ("Oleh", "Freelance product designer in Lviv, clients in the US", "Can’t get clear feedback from clients: endless Slack threads and comments in Figma that contradict each other. Tried recording Loom videos — clients don’t watch them. Works late because of the time difference."),
            ("Priya", "Growth marketer at a fintech start-up, London", "Has 400 open-ended survey answers and no time to analyse them. Tried ChatGPT but didn’t trust the results — “it invented a quote.” Her manager wants insights by Monday.")]
BINGO = ["Tell me about the last time …", "What’s the hardest part about …?", "Why was it hard?",
         "What have you tried so far?", "Didn’t pitch the idea", "Can you dive deeper into that?",
         "What don’t you love about …?", "Took notes / listened, not talked", "Is there anything else I should have asked?"]
PRES = [("1", "Our target audience is …", "Our target audience is "),
        ("2", "The respondents admitted / suggested / raised concerns that …", "Over half of the respondents "),
        ("3", "The burning problem is … It warrants solving because …", "The burning problem is "),
        ("4", "Next step: we’ll roll out an MVP / run an A/B test / do more interviews …", "As a next step, we’ll ")]
FBK = ["They listened more than they talked.", "They didn’t pitch the idea too early.", "They asked about my real experience, not hypotheticals.",
       "They found my real pain point.", "The new product solves my problem.", "They used words from the lesson."]

def card(k, plus=False, reveal=False, label="Show answer", shuffle=True):
    pc = " pluscard" if plus else ""
    sh = '<button class="l" onclick="shuf(\'%s\')">Shuffle</button>' % k if shuffle else ""
    rv = '<button class="c" onclick="rev(\'%s\')">%s</button>' % (k, label) if reveal else ""
    return ('<div class="card%s"><span class="cnt" id="%sn"></span><div class="big" id="%sw" style="font-size:24px"></div>'
            '<div class="hint" id="%sh"></div><div class="ans" id="%sa"></div></div>'
            '<div class="ctrl"><button class="l" onclick="step(\'%s\',-1)">← Back</button>%s<button onclick="step(\'%s\',1)">Next →</button>%s</div>'
            % (pc, k, k, k, k, k, rv, k, sh))

def lvl(sid):
    return ('<div class="lvl"><button class="on" onclick="lv(\'%s\',0,this)">Base</button>'
            '<button class="p" onclick="lv(\'%s\',1,this)">★ Level up</button></div>' % (sid, sid))

chips = lambda xs, g="": '<div class="vocab%s">%s</div>' % (g, "".join("<span>%s</span>" % x for x in xs))

def tf_list(items):
    return '<ol class="ex">' + "".join(
        '<li>%s <span class="tfx" data-a="%s" data-c="%s"><button onclick="tf(this,1)">T</button><button onclick="tf(this,0)">F</button></span><span class="fb"></span></li>'
        % (st, "1" if a else "0", c.replace('"', "&quot;")) for st, a, c in items) + '</ol>'
tf_html = '<div class="vA">' + tf_list(TFA) + '</div><div class="vB">' + tf_list(TFB) + '</div>'

def yt(v, a, b):
    return ('<div class="yt"><iframe src="https://www.youtube-nocookie.com/embed/%s?start=%d&end=%d&rel=0" '
            'title="video" allow="encrypted-media; picture-in-picture" allowfullscreen></iframe></div>' % (v, a, b))
def frags(key, v):
    out = ""
    for i, (tc, a, b, name, qs) in enumerate(FRAG[key]):
        out += ('<div class="frag"><div class="fh"><b>Part %d</b> · %s · <span class="tc">%s</span> '
                '<a class="ytl" href="https://www.youtube.com/watch?v=%s&t=%ds" target="_blank" rel="noopener">▶ watch on YouTube</a></div>' % (i + 1, name, tc, v["id"], a))
        out += yt(v["id"], a, b) + '<div class="lf"><b>Listen for:</b> ' + "".join("<span>%s</span>" % w for w in VOC_PARTS[key][i]) + '</div><ol class="ex">'
        for j, (q, ans) in enumerate(qs):
            out += '<li>%s <button class="mini" onclick="sa(\'f%s%d%d\')">answer</button><span class="sa fa" id="f%s%d%d">%s</span></li>' % (q, key, i, j, key, i, j, ans)
        out += '</ol></div>'
    return out
def vhead(v):
    return '<div class="vt"><b>“%s”</b><span>%s — %s · <a href="https://www.youtube.com/watch?v=%s" target="_blank" rel="noopener">▶ open the whole video on YouTube</a></span></div>' % (v["slogan"], v["title"], v["who"], v["id"])
VSW = '<div class="vsw"><button class="a on" onclick="vid(\'A\')">Video A</button><button class="b" onclick="vid(\'B\')">Video B</button></div>'
gaps_html = '<ol class="ex">' + "".join(
    '<li>%s <input class="gap" data-a="%s" autocomplete="off"> <b>%s</b></li>' % (a, ans, b) for a, b, ans in GAPS) + '</ol>'
cls_html = '<div class="cls">' + "".join(
    '<b>%s</b><span class="opt" data-a="%s">%s</span>' % (w, t, "".join('<button onclick="pick(this)">%s</button>' % o for o in ["adjective + noun", "noun + noun", "verb + noun"]))
    for w, t in CLS) + '</div>'
defs_html = '<div class="defs">' + "".join('<div><b>%s</b> %s</div>' % (l, d) for l, d in DEFS) + '</div>'
opts = '<option value="">—</option>' + "".join('<option value="%s">%s</option>' % (l, l) for l, _ in DEFS)
match_html = '<div class="match">' + "".join(
    '<b>%d &nbsp;%s</b><select class="sel" data-a="%s">%s</select>' % (i + 1, w, a, opts) for i, (w, a) in enumerate(MATCH)) + '</div>'
opt_html = '<ol class="ex">' + "".join(
    '<li>%s <span class="opt" data-a="%s">%s</span>%s</li>' % (a, o[c], " ".join('<button onclick="pick(this)">%s</button>' % x for x in o), end)
    for a, o, c, end in OPT) + '</ol>'

def useset(words, sid):
    return ('<div class="use2" data-g="%s">' % sid + "".join('<button onclick="used(this)">%s</button>' % w for w in words)
            + '<span class="pt cnt2"></span></div>')
profile_html = "".join('<tr><td class="lab"><b>%s</b><br><span class="q">%s</span><div class="w">Use: %s</div></td><td><textarea rows="2"></textarea></td><td><textarea rows="2"></textarea></td></tr>'
                       % (h, q, ", ".join("<i>%s</i>" % w for w in ws)) for h, q, ws in PROFILE)
fix_html = '<ol class="ex">' + "".join('<li><span class="bad">✗ %s</span><br><input class="fixin" placeholder="✓ Your better question …"> <button class="mini" onclick="sa(\'fx%d\')">compare</button><span class="sa fa" id="fx%d">✓ %s</span></li>' % (b, k, k, g) for k, (b, g) in enumerate(FIX)) + '</ol>'
TYPES = ["—", "open-ended", "yes/no", "rating (1–10)", "multiple-choice"]
survey_html = "".join('<tr><td>%d</td><td><input class="sq"></td><td><select class="sel st">%s</select></td><td><select class="sel sd"><option>—</option><option>qualitative</option><option>quantitative</option></select></td></tr>'
                      % (n, "".join("<option>%s</option>" % t for t in TYPES)) for n in range(1, 7))
personas_html = '<div class="cats">' + "".join('<div><b>%s</b><span class="q">%s</span><br>%s</div>' % (n, r, pain) for n, r, pain in PERSONAS) + '</div>'
notes_html = "".join('<tr><td><input></td><td><input></td><td style="width:110px;text-align:center"><input type="checkbox"></td></tr>' for _ in range(4))
bingo_html = "".join('<button onclick="bng(this)">%s</button>' % b for b in BINGO)
pres_html = "".join('<tr><td class="lab"><b>%s</b> %s</td><td><textarea rows="2" class="ps">%s</textarea></td></tr>' % (n, h, start) for n, h, start in PRES)
fbk_html = "".join('<label><input type="checkbox"> %s</label>' % f for f in FBK)

body = '''
<header><div class="n">1.1</div><h1>Research in tech</h1><div class="t">LESSON</div></header>
<div class="outc"><b>Lesson outcome</b>You can use a range of vocabulary related to market and user research.</div>
<div class="vbox"><details open><summary>📖 Vocabulary of this lesson — click to hide / show</summary><div class="in">
 <h4>From the video (Exercises 2–5) — Video A: How To Talk To Users</h4>__VVA__
 <h4>From the video — Video B: Eric Migicovsky</h4>__VVB__
 <h4>Collocations (Exercise 6)</h4>__V1__
 <h4>Words and phrases (Exercise 7)</h4>__V2__
 <h4>Book word → what people in tech often say today</h4>
 <table class="sp map"><tr><th>In the book</th><th>In tech today</th></tr>
 <tr><td>focus group</td><td>user interviews, usability tests (focus groups are still used in marketing)</td></tr>
 <tr><td>product tester</td><td>beta tester, early adopter</td></tr>
 <tr><td>desk research</td><td>competitor analysis, market research reports, social listening</td></tr>
 <tr><td>customer satisfaction</td><td>CSAT, NPS, app ratings</td></tr>
 <tr><td>online surveys</td><td>in-app surveys, pop-up polls</td></tr>
 <tr><td>viable</td><td>MVP (minimum viable product), product-market fit</td></tr>
 </table>
 <h4>★ Level up: research words people use in tech</h4>__V3__
</div></details></div>
<a href="../../../index.html" style="display:inline-flex;align-items:center;gap:6px;background:#fff;border:1.5px solid #d0d5e2;border-radius:12px;padding:9px 16px;min-height:44px;font-weight:700;text-decoration:none;box-shadow:0 1px 3px rgba(20,30,60,.08);margin:12px 22px 0">🏠 My dashboard</a>
<nav>__NAV__</nav>
<main>

<section id="s1" class="sec">
 <div class="bsec">Lead-in</div>
 __LVL1__
 <div class="base"><p class="ins"><b>1</b>Discuss these questions.</p>__C_w__</div>
 <div class="plus"><p class="ins"><b>1</b><span class="star">★</span>Discuss. Give reasons and examples from your work.</p>__CP_wp__</div>
</section>

<section id="s2" class="sec">
 <div class="bsec v">VIDEO</div>
 __VSW__
 <div class="vA">__VHA__<p class="ins"><b>2</b>You are going to watch parts of a talk by a Y Combinator partner who used to work at Airbnb. Who should a start-up talk to before it builds a product? What would you ask them? Make a list.</p></div>
 <div class="vB">__VHB__<p class="ins"><b>2</b>You are going to watch parts of a talk by the founder of Pebble, one of the first smartwatches. What mistakes do people make when they talk to users? Make a list.</p></div>
 <textarea class="list" placeholder="…"></textarea>
</section>

<section id="s3" class="sec">
 <div class="bsec v">VIDEO</div>
 __VSW__
 <div class="vA">__VHA__</div><div class="vB">__VHB__</div>
 <p class="ins"><b>3</b>Watch the parts of the video. Were any of your ideas from Exercise 2 mentioned? Answer the questions for each part.</p>
 <div class="vA">__FA__</div>
 <div class="vB">__FB__</div>
</section>

<section id="s4" class="sec">
 <div class="bsec v">VIDEO</div>
 __VSW__
 <div class="vA">__VHA__</div><div class="vB">__VHB__</div>
 <p class="ins"><b>4</b>Watch again and decide if these sentences are true (T) or false (F). Correct the false sentences.</p>
 __TF__
</section>

<section id="s5" class="sec">
 <div class="bsec v">VIDEO</div>
 __LVL5__
 <div class="base">__VSW__
  <div class="vA"><p class="ins"><b>5</b>Discuss. He says users usually have good problems but bad solutions. What does he mean? Has a client or manager ever asked you for a feature that turned out to be the wrong solution? Who talks to users in your company?</p></div>
  <div class="vB"><p class="ins"><b>5</b>Discuss. Which of the three mistakes do you make most often at work? Ask your teacher his five questions about a real problem they have at work — then swap.</p></div>
  <div class="phr"><span>What he means is …</span><span>I think that’s true because …</span><span>In my experience, …</span><span>The hardest part about … is …</span><span>The last time I …</span></div></div>
 <div class="plus"><p class="ins"><b>5</b><span class="star">★</span>Which method would you choose for each research question? Is it primary or secondary, qualitative or quantitative? Explain, then check.</p>__CR_p__
  <div class="phr g" style="margin-top:12px"><span>I’d go for … because …</span><span>This is a qualitative / quantitative question.</span><span>We could carry out … with a sample of …</span><span>Desk research would be cheaper, but …</span></div></div>
</section>

<section id="s6" class="sec">
 <div class="bsec">Vocabulary<span class="sub">Terms in market research</span></div>
 <p class="ins"><b>6A</b>Complete the sentences with the words in the box to make collocations.</p>
 <div class="box"><span>customer</span><span>desk</span><span>focus</span><span>in-depth</span><span>launch</span><span>online</span><span>sample</span><span>target</span></div>
 __GAPS__
 <div class="ctrl"><button class="c" onclick="chk('#s6 .gap')">Check</button><button class="l" onclick="showAns('#s6 .gap')">Show answers</button><span class="pt" id="s6pt"></span></div>
 <p class="ins" style="margin-top:26px"><b>B</b>Are the collocations in Exercise 6A adjective + noun, noun + noun or verb + noun?</p>
 __CLS__
</section>

<section id="s7" class="sec">
 <div class="bsec">Vocabulary<span class="sub">Terms in market research</span></div>
 __LVL7__
 <div class="base"><p class="ins"><b>7</b>Match the words and phrases (1–10) with the definitions (a–j).</p>
  __DEFS__ __MATCH__
  <div class="ctrl"><button class="c" onclick="chk('#s7 .sel')">Check</button><button class="l" onclick="showAns('#s7 .sel')">Show answers</button><span class="pt" id="s7pt"></span></div></div>
 <div class="plus"><p class="ins"><b>7</b><span class="star">★</span>Research words people use in tech. Read the explanation and say the word. Then tell a short story from your work where you use it.</p>__CPR_bp__</div>
</section>

<section id="s8" class="sec">
 <div class="bsec">Vocabulary<span class="sub">Terms in market research</span></div>
 __LVL8__
 <div class="base"><p class="ins"><b>8</b>Choose the best option to complete the explanations of the underlined words and phrases.</p>__OPT__</div>
 <div class="plus"><p class="ins"><b>8</b><span class="star">★</span>Which verbs go with it? Say as many as you can, then make a sentence about your work.</p>__CPR_op__</div>
</section>

<section id="s9" class="sec">
 <div class="bsec">Vocabulary<span class="sub">Terms in market research</span></div>
 __LVL9__
 <div class="base"><p class="ins"><b>9</b>Discuss. Is it important to do market research before launching a new product? What kind of information would a company need? Use vocabulary from Exercises 6A and 7.</p>
  __V12__</div>
 <div class="plus"><p class="ins"><b>9</b><span class="star">★</span>A real-life problem. Make a research plan in two minutes, then defend it. Your teacher plays a sceptical stakeholder.</p>__CP_pp__
  <div class="phr g" style="margin-top:12px"><span>Given the budget, I’d …</span><span>The risk is that …</span><span>That would give us a rough idea, but …</span><span>The sample is too small to …</span></div></div>
</section>

<section id="s10" class="sec">
 <div class="bsec">PROJECT<span class="sub">How market research affects brands</span></div>
 __LVL10__
 <div class="base">
 <div class="subnav"><button class="on" onclick="sub10(this,'p10a')">10A</button><button onclick="sub10(this,'p10b')">10B</button><button onclick="sub10(this,'p10c')">10C</button><button onclick="sub10(this,'p10d')">10D</button></div>

 <div class="sp10 on" id="p10a">
  <p class="ins"><b>10A</b>Think of an everyday product or app you use. Choose two well-known brands for it and fill in the brand profile. Use the words under each question.</p>
  <div class="chips"><span>Notion vs Obsidian</span><span>Duolingo vs Babbel</span><span>Spotify vs Apple Music</span><span>Revolut vs Monobank</span><span>Slack vs Microsoft Teams</span><span>Figma vs Canva</span></div>
  <table class="form"><tr><th></th><th><input class="hd" placeholder="Brand 1 …"></th><th><input class="hd" placeholder="Brand 2 …"></th></tr>
   __PROFILE__
  </table>
  <p class="ins" style="margin-top:16px">Click a word when you use it while you speak.</p>
  __USE_A__
 </div>

 <div class="sp10" id="p10b">
  <p class="ins"><b>10B</b>Come up with a new product or feature related to the original one. Then write a survey to find out what customers feel about it and what they would like.</p>
  <table class="form"><tr><td class="lab">My new product / feature:</td><td><input placeholder="e.g. an AI meeting summary inside Slack"></td></tr>
   <tr><td class="lab">Target audience:</td><td><input placeholder="Who is it for?"></td></tr>
   <tr><td class="lab">Sample size:</td><td><input placeholder="How many respondents will you survey? Why that number?"></td></tr></table>
  <p class="ins" style="margin-top:18px">Step 1. Fix the bad questions. They are leading, hypothetical or about features. Rewrite them, then compare.</p>
  __FIX__
  <p class="ins" style="margin-top:18px">Step 2. Write your survey. For each question, choose the type.</p>
  <table class="form sv"><tr><th>#</th><th>Question</th><th>Type</th><th>Data</th></tr>__SURVEY__</table>
  <div class="ctrl"><button class="c" onclick="mix()">Check my mix</button><span class="pt" id="mixr"></span></div>
 </div>

 <div class="sp10" id="p10c">
  <p class="ins"><b>10C</b>Take turns playing the respondent and the researcher. Interview your teacher and take notes. Then answer your teacher’s questions.</p>
  <div class="cats g" style="grid-template-columns:repeat(4,1fr)">
   <div><b>Their life, not your idea</b>Don’t pitch the feature. Ask how they do things now.</div>
   <div><b>The past, not the future</b>“Tell me about the last time you …” — not “Would you use …?”</div>
   <div><b>Listen, not talk</b>Let them open up. Dive deeper with follow-up questions.</div>
   <div><b>Compliments are not data</b>“Great idea!” tells you nothing. Ask what they actually did.</div>
  </div>
  <div class="phr"><span>Tell me about the last time you …</span><span>What’s the hardest part about …?</span><span>Why was it hard?</span><span>What have you tried so far?</span><span>What don’t you love about …?</span><span>Can you dive deeper into that?</span><span>Is there anything else I should have asked?</span></div>
  <details class="tch"><summary>For the teacher: choose a respondent</summary>__PERSONAS__</details>
  <p class="ins" style="margin-top:14px">Interview notes</p>
  <table class="form"><tr><th>My question</th><th>What they said</th><th>Pain point?</th></tr>__NOTES__</table>
  <p class="ins" style="margin-top:18px">Phrase bingo — the teacher clicks a square when the researcher does it.</p>
  <div class="bingo" id="bingo">__BINGO__</div><div class="pt" id="bingor" style="margin:6px 0 0"></div>
 </div>

 <div class="sp10" id="p10d">
  <p class="ins"><b>10D</b>Use the answers to create a brand profile for your new product. Prepare a two-minute presentation, then get feedback from the respondent: how well did you include their wishes and needs?</p>
  <table class="form">__PRES__</table>
  <div class="ctrl"><button class="c" onclick="script()">Build my script</button><button class="l" onclick="copyScript()">Copy</button><span class="msg" id="smsg"></span></div>
  <div class="sa" id="scr"></div>
  <p class="ins" style="margin-top:18px">Feedback from the respondent</p>
  <div class="fbk">__FBK__</div>
 </div>
 </div>

 <div class="plus">
  <p class="ins"><b>10</b><span class="star">★</span>Do 10A–10C as in Base. In 10D, present to a sceptical US stakeholder — your teacher. Answer each challenge with words from today’s lesson.</p>
  __CP_ch__
  <div class="phr g" style="margin-top:12px"><span>That’s a fair point, but …</span><span>It’s a small sample, but the pattern was clear: …</span><span>This isn’t a compliment — it’s what they actually did: …</span><span>It warrants solving because …</span><span>The next step would be to roll out …</span><span>To get hard data, we’ll …</span></div>
 </div>
</section>

<section id="s11" class="sec">
 <div class="bsec">Self-assessment</div>
 <p class="ins">How well have you achieved the lesson outcome? 0 = I need more practice, 5 = I know this well.</p>
 <div class="score" id="score"><button onclick="sc(this)">0</button><button onclick="sc(this)">1</button><button onclick="sc(this)">2</button><button onclick="sc(this)">3</button><button onclick="sc(this)">4</button><button onclick="sc(this)">5</button></div>
 <p class="ins" style="margin-top:22px">Words I used today. Click every word or phrase you actually used in the lesson.</p>
 __USE_ALL__
 <div class="ctrl"><button class="c" onclick="toMine()">Put words I haven’t used into My phrases</button><span class="msg" id="tmsg"></span></div>
 <p class="ins" style="margin-top:22px">My phrases: write 5 phrases from today you want to remember — the whole phrase, not one word: <i>gauge interest in a feature</i>, not <i>gauge</i>.</p>
 <div class="mine" id="mine"><input placeholder="1. …"><input placeholder="2. …"><input placeholder="3. …"><input placeholder="4. …"><input placeholder="5. …"></div>
 <div class="ctrl"><button class="c" onclick="copyMine()">Copy my phrases</button><span class="msg" id="cmsg"></span></div>
</section>
</main>
<footer style="max-width:980px;margin:0 auto;padding:0 22px 30px;font-size:12px;color:var(--grey)">Valentyna Hordiienko · Middle Learning Architect</footer>
'''

NAV = "".join('<button data-s="s%d"%s>%d</button>' % (i, ' class="on"' if i == 1 else "", i) for i in range(1, 11)) + '<button data-s="s11">✓</button>'
LABELS = {"op": "Show verbs", "p": "Show a suggestion"}
rep = {"__VSW__": VSW, "__VHA__": vhead(VA), "__VHB__": vhead(VB), "__FA__": frags("A", VA), "__FB__": frags("B", VB), "__VVA__": "".join('<div class="pl">Part %d · %s</div>' % (i + 1, FRAG["A"][i][0]) + chips(p) for i, p in enumerate(VOC_PARTS["A"])), "__VVB__": "".join('<div class="pl">Part %d · %s</div>' % (i + 1, FRAG["B"][i][0]) + chips(p) for i, p in enumerate(VOC_PARTS["B"])), "__V1__": chips(VOC_BOOK), "__V2__": chips(VOC_7), "__V3__": chips(VOC_UP, " g"), "__V12__": chips(VOC_BOOK + VOC_7),
       "__NAV__": NAV, "__PROFILE__": profile_html, "__USE_A__": useset(USE_A, "a"), "__FIX__": fix_html, "__SURVEY__": survey_html, "__PERSONAS__": personas_html, "__NOTES__": notes_html, "__BINGO__": bingo_html, "__PRES__": pres_html, "__FBK__": fbk_html, "__USE_ALL__": useset(VOC_BOOK + VOC_7 + VOC_VA + VOC_VB + VOC_UP, "all"), "__TF__": tf_html, "__GAPS__": gaps_html, "__CLS__": cls_html, "__DEFS__": defs_html,
       "__MATCH__": match_html, "__OPT__": opt_html}
for n in (1, 5, 7, 8, 9, 10):
    rep["__LVL%d__" % n] = lvl("s%d" % n)
for k, v in rep.items():
    body = body.replace(k, v)
def sub(m):
    f, k = m.group(1), m.group(2)
    return card(k, plus="P" in f, reveal="R" in f, label=LABELS.get(k, "Show answer"))
body = re.sub(r"__C(P?R?)_(\w+)__", sub, body)
assert "__" not in body.replace("___", ""), re.findall(r"__\w+__", body)

js = r'''
const D=__D__;
const st={},ord={};for(const k in D){st[k]=0;ord[k]=D[k].map((_,i)=>i)}
const $=id=>document.getElementById(id);
const big=t=>'<span style="color:var(--ink);font-size:18px;font-weight:400">'+t+'</span>';
function render(k){const d=D[k][ord[k][st[k]]];$(k+"n").textContent=(st[k]+1)+" / "+D[k].length;const a=$(k+"a");a.classList.remove("show");const w=$(k+"w"),h=$(k+"h");
 if(k=="w"||k=="wp"){w.textContent=d;h.textContent=""}
 else if(k=="bp"){w.textContent=d[0];h.textContent="What’s the word?";a.innerHTML="<b>"+d[1]+"</b> — "+d[2]}
 else if(k=="op"){w.textContent=d[0];h.textContent="Which verbs can you use?";a.textContent=d[1]}
 else if(k=="p"){w.textContent=d[0];h.textContent="Which method would you choose?";a.textContent=d[1]}
 else if(k=="pp"||k=="ch"){w.textContent=d[0];h.innerHTML=d[1]?big(d[1]):(k=="ch"?"Answer the stakeholder.":"")}
}
function step(k,n){const L=D[k].length;st[k]=(st[k]+n+L)%L;render(k)}
function rev(k){$(k+"a").classList.toggle("show")}
function shuf(k){const a=ord[k];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}st[k]=0;render(k)}
function lv(s,u,b){$(s).classList.toggle("up",!!u);b.parentNode.querySelectorAll("button").forEach(x=>x.classList.remove("on"));b.classList.add("on")}
function sa(id){$(id).classList.toggle("show")}
const norm=s=>s.trim().toLowerCase().replace(/[’']/g,"'").replace(/\s+/g," ");
function chk(q){let ok=0,all=0;document.querySelectorAll(q).forEach(e=>{all++;const r=norm(e.value)==norm(e.dataset.a);e.classList.toggle("ok",r);e.classList.toggle("no",!r&&e.value!=="");if(r)ok++});
 const sec=document.querySelector(q).closest("section");const pt=$(sec.id+"pt");if(pt)pt.textContent=ok+" / "+all}
function showAns(q){document.querySelectorAll(q).forEach(e=>{e.value=e.dataset.a;e.classList.add("ok");e.classList.remove("no")})}
function tf(b,v){const s=b.parentNode,li=s.parentNode,r=String(v)==s.dataset.a;
 s.querySelectorAll("button").forEach(x=>x.className="");b.className=r?"ok":"no";li.querySelector(".fb").textContent=r?(s.dataset.a=="0"?"✓ False. ":"✓ True. ")+s.dataset.c:"Not quite — listen again."}
function vid(k){document.body.classList.toggle("vb",k=="B");document.querySelectorAll(".vsw button").forEach(x=>x.classList.toggle("on",x.classList.contains(k.toLowerCase())))}
function pick(b){const s=b.parentNode,r=b.textContent==s.dataset.a;s.querySelectorAll("button").forEach(x=>x.className="");b.className=r?"ok":"no"}

function sub10(b,id){b.parentNode.querySelectorAll("button").forEach(x=>x.classList.remove("on"));b.classList.add("on");document.querySelectorAll("#s10 .sp10").forEach(x=>x.classList.toggle("on",x.id==id))}
function used(b){b.classList.toggle("on");cnt2(b.parentNode)}
function cnt2(g){const a=g.querySelectorAll("button").length,o=g.querySelectorAll("button.on").length;g.querySelector(".cnt2").textContent=o+" / "+a+" used"}
document.querySelectorAll(".use2").forEach(cnt2);
function mix(){const t=[...document.querySelectorAll("#p10b .st")].map(x=>x.value),q=[...document.querySelectorAll("#p10b .sq")].filter(x=>x.value.trim()).length;
 const need=["open-ended","yes/no","rating (1–10)","multiple-choice"],miss=need.filter(n=>!t.includes(n));
 const d=[...document.querySelectorAll("#p10b .sd")].map(x=>x.value);const ql=d.filter(x=>x=="qualitative").length,qn=d.filter(x=>x=="quantitative").length;
 mixr.textContent=q+" questions · "+ql+" qualitative, "+qn+" quantitative · "+(miss.length?"Missing: "+miss.join(", "):"Great mix of question types ✓")}
function bng(b){b.classList.toggle("on");const c=[...document.querySelectorAll("#bingo button")].map(x=>x.classList.contains("on"));
 const L=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]];const n=L.filter(l=>l.every(i=>c[i])).length;
 bingor.textContent=c.every(Boolean)?"FULL HOUSE! 🎉":n?"BINGO! "+n+" line"+(n>1?"s":""):c.filter(Boolean).length+" / 9"}
function script(){const t=[...document.querySelectorAll("#p10d .ps")].map(x=>x.value.trim()).filter(Boolean);scr.innerHTML=t.map(x=>"<p style='margin:0 0 8px'>"+x.replace(/</g,"&lt;")+"</p>").join("");scr.classList.add("show")}
function copyScript(){const t=scr.innerText.trim();if(!t){smsg.textContent="Build your script first.";return}try{navigator.clipboard.writeText(t).then(()=>smsg.textContent="Copied!",()=>smsg.textContent="Select and copy manually.")}catch(e){smsg.textContent="Select and copy manually."}}
function toMine(){const un=[...document.querySelectorAll('.use2[data-g="all"] button:not(.on)')].map(x=>x.textContent);const ins=[...document.querySelectorAll("#mine input")];let k=0;
 ins.forEach(i=>{if(!i.value.trim()&&k<un.length)i.value=un[k++]});tmsg.textContent=un.length?"Added "+k+" phrases you haven’t used yet.":"You used them all! 🎉"}
function copyMine(){const t=[...document.querySelectorAll("#mine input")].map(x=>x.value.trim()).filter(Boolean).join("\n");if(!t){cmsg.textContent="Write your phrases first.";return}
 try{navigator.clipboard.writeText(t).then(()=>cmsg.textContent="Copied!",()=>cmsg.textContent="Select the text and copy it manually.")}catch(e){cmsg.textContent="Select the text and copy it manually."}}
function sc(b){document.querySelectorAll("#score button").forEach(x=>x.classList.remove("on"));b.classList.add("on")}
document.querySelectorAll("nav button").forEach(b=>b.onclick=()=>{document.querySelectorAll("nav button,.sec").forEach(x=>x.classList.remove("on"));b.classList.add("on");$(b.dataset.s).classList.add("on")});
$("s1").classList.add("on");for(const k in D)render(k);
'''.replace("__D__", json.dumps(D, ensure_ascii=False))

html = ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
        '<title>1.1 Research in tech — Lesson</title>\n'
        '<link href="https://fonts.googleapis.com/css2?family=Fira+Sans:wght@300;400;500;600&display=swap" rel="stylesheet">\n'
        '<style>' + css + '</style></head><body>' + body + '<script>' + js + '</script></body></html>')
open(OUT, "w").write(__import__("ak_inject").ak(html))
print("ok", len(html))
