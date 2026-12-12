"""B1 2.1 — two narrated news videos (replace the coursebook video 2.1.1). One narrator, informational.
Each item: (sentence, scene). Scene kinds (drawn by make_video_2_1.py):
  ("icons", [(emoji_or_DRONE, label), ...])      ("big", text, subtitle)      ("bars", [(label, value, value_text), ...], title)
  ("flow", [(emoji, label), ...], caption)       ("vs", (emoji, label), (emoji, label), caption)
Facts checked Dec 2026 (MoD / Reuters / Kyiv Post / KSE / Fox News for defence tech; Fast Company / CNBC / Forrester for SaaS)."""

MILTECH = [
 ("Welcome to Business Today.", ("big", "Business Today", "Growing sectors · Ukraine")),
 ("A few years ago, most people thought of Ukraine's economy in terms of agriculture, steel and IT.", ("icons", [("🌾", "agriculture"), ("🏭", "steel"), ("💻", "IT")])),
 ("Today, one new industry is getting a lot of attention: defence technology.", ("icons", [("🛡️", "defence technology")])),
 ("Before 2022, Ukraine had about ten companies that produced drones. Now there are around five hundred.", ("bars", [("before 2022", 10, "≈10"), ("now", 500, "≈500")], "drone companies in Ukraine")),
 ("According to the Ministry of Defence, the industry's production capacity has grown from one billion dollars to about thirty-five billion.", ("bars", [("2022", 1, "$1 bn"), ("2026", 35, "$35 bn")], "production capacity")),
 ("In 2025, Ukrainian factories produced around four million drones, and the government wants to make more than seven million this year.", ("bars", [("2025", 4, "4 million"), ("2026 plan", 7, "7+ million")], "drones produced")),
 ("The industry grew so fast that companies can now produce more than the state can buy.", ("vs", ("🏭", "production"), ("🏛️", "state orders"), "supply > demand")),
 ("That is why, in February 2026, Ukraine allowed defence companies to export for the first time since the full-scale invasion.", ("big", "February 2026", "exports open for the first time")),
 ("The plan is to open ten export centres in Europe.", ("icons", [("📍", "")] * 10 + [("🇪🇺", "10 export centres in Europe")])),
 ("Some companies have already started production abroad. In Germany, a Ukrainian-German joint venture is building drones.", ("flow", [("🇺🇦", "Ukraine"), ("🤝", "joint venture"), ("🇩🇪", "Germany")], "production abroad")),
 ("The state platform Brave1 helps start-ups test their ideas and find investors.", ("flow", [("🚀", "start-ups"), ("🧪", "test ideas"), ("💰", "investors")], "Brave1 · state platform")),
 ("It connects more than two and a half thousand companies and over five thousand products.", ("bars", [("companies", 2500, "2,500+"), ("products", 5000, "5,000+")], "inside Brave1")),
 ("A special regime called Defence City gives companies tax incentives and simpler customs rules.", ("icons", [("🧾", "tax incentives"), ("🛃", "simpler customs")])),
 ("What makes this industry different? Speed.", ("big", "⚡ Speed", "what makes it different")),
 ("A team can get feedback from soldiers, change the software and send an update within weeks, not years.", ("flow", [("💬", "feedback"), ("⌨️", "change the software"), ("🔄", "update")], "weeks, not years")),
 ("Many experts say the real value is no longer the drone itself, but the software inside it.", ("vs", ("DRONE", "the drone"), ("💾", "the software"), "the real value = software")),
 ("But the industry has two big problems: money and people.", ("icons", [("💸", "money"), ("👩‍💻", "people")])),
 ("Investors put only around one hundred and thirty million dollars into the sector in 2025.", ("big", "$130 million", "invested in 2025")),
 ("And companies say they can't find enough engineers, especially software developers.", ("big", "Wanted:", "software developers")),
 ("From garage start-ups to a global player. Business Today will follow this story.", ("flow", [("🏠", "garage start-ups"), ("🌍", "global player")], "Business Today")),
]

SAAS = [
 ("Welcome to Business Today.", ("big", "Business Today", "Growing sectors · Software")),
 ("For twenty years, software as a service, or SaaS, was one of the most reliable businesses in the world.", ("big", "SaaS", "software as a service · 20 years of growth")),
 ("Companies paid every month for tools like Salesforce, Jira or Slack.", ("icons", [("☁️", "Salesforce"), ("📋", "Jira"), ("💬", "Slack")])),
 ("But in 2026, investors started to ask a scary question: do we still need them?", ("big", "Do we still need them?", "investors, 2026")),
 ("Between mid-January and mid-February, around one trillion dollars disappeared from the value of software companies.", ("big", "−$1 trillion", "in about one month")),
 ("The main software index had its worst month since the financial crisis of 2008.", ("big", "Worst month since 2008", "the main software index")),
 ("Even Microsoft fell by more than ten percent.", ("big", "Microsoft −10%", "even the giants fell")),
 ("The fall turned into a panic in early February, when Anthropic released new AI agents for its Claude tools, including one that automates legal work.", ("flow", [("🤖", "new AI agents"), ("⚖️", "legal work"), ("📉", "panic")], "early February 2026")),
 ("Investors suddenly imagined AI agents doing the jobs that software companies charge for. Journalists called it the SaaSpocalypse.", ("big", "SaaSpocalypse", "SaaS + apocalypse")),
 ("Why is this a problem? Most SaaS companies use seat-based pricing: a company pays for every user, every month.", ("icons", [("💺", "")] * 5 + [("💳", "pay per user, per month")])),
 ("If one person with AI agents can do the work of five, the customer needs fewer seats.", ("vs", ("👥", "5 people = 5 seats"), ("🧑‍💻", "1 person + AI = 1 seat"), "fewer seats")),
 ("Some companies are also building their own simple tools with AI instead of buying software.", ("vs", ("🛒", "buy"), ("🛠️", "build with AI"), "build vs buy")),
 ("But not everyone agrees.", ("big", "But…", "not everyone agrees")),
 ("Nvidia's CEO, Jensen Huang, said the idea that AI will replace software companies is the most illogical thing in the world.", ("big", "“Illogical”", "Nvidia’s CEO about the panic")),
 ("And the big tech companies are spending more than ever: over four hundred and seventy billion dollars on AI infrastructure this year.", ("big", "$470 billion+", "AI infrastructure, 2026")),
 ("Many analysts think SaaS won't die, but it will change.", ("big", "Not dead", "but changing")),
 ("Prices will move from paying per user to paying for usage or results.", ("flow", [("💺", "per user"), ("📊", "usage or results")], "new pricing")),
 ("Strong players with a lot of customer data will survive. Weaker ones will struggle.", ("vs", ("💪", "strong players + data"), ("😰", "weaker players"), "survive vs struggle")),
 ("So, is software dead? Not dead. But the rules of the game have changed.", ("big", "New rules", "is software dead? No.")),
]
