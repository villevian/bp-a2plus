LEVEL = "B1"
ACC, ACC2 = "#e8894a", "#fbeadb"
HOME_ACC = "#ff6b3d"   # student home page accent for B1 (brighter orange than the lesson pages)
VARIANTS = {"1.1": ["all"], "1.2": ["all"], "1.3": ["all"], "1.4": ["all"], "1.5": ["all"], "2.1": ["all"], "2.2": ["all"], "2.3": ["all"], "2.4": ["all"], "2.5": ["all"], "W2": ["all"], "4.2": ["all"], "4.3": ["all"], "4.4": ["all"], "4.5": ["all"]}
GRAD = ("#c4642a", "#f2a66e")
PAGES = {"1.1": ["flip", "lesson", "speak", "hw", "words", "clean", "extra"], "1.2": ["flip", "lesson"], "1.3": ["flip", "lesson", "hw"], "1.4": ["lesson", "hw", "hw-17"], "1.5": ["lesson"], "2.1": ["miltech", "hw-miltech", "saas"], "2.2": ["lesson", "hw", "extra"], "2.3": ["lesson", "hw"], "2.4": ["lesson", "hw"], "2.5": ["lesson", "hw"], "W2": ["lesson", "review"], "4.2": ["lesson", "extra"], "4.3": ["lesson"], "4.4": ["lesson"], "4.5": ["lesson"]}
TEACHER = True
VOCAB = True
GLOSSARY = True
# (number, title, focus, tag kept|updated|new, status ready|soon)
U = [
 ("1", "Career choices", [
  ("1.1", "Transferable skills", "Skills that survive AI · Vocabulary: transferable skills · Project: a job description for a remote tech role", "updated", "ready"),
  ("1.2", "Careers advice", "Tech Careers Live: a recruiter’s advice · Advice and suggestions · Improving a LinkedIn profile · Two job offers", "updated", "ready"),
  ("1.3", "Building rapport", "Beata’s first day · Questions to build rapport · Present perfect · Role-plays: first call, meetup, new junior", "kept", "ready"),
  ("1.4", "Networking", "Networking at meetups, online events and on LinkedIn", "kept", "ready"),
  ("1.5", "Writing: Introducing yourself", "LinkedIn / Slack intro message · Adverbs of degree", "both", "ready", "Email introducing yourself · Formal and informal language · Adverbs of degree"),
  ("W1", "Business workshop: Remote hiring", "Online job interviews · Discuss candidates", "updated", "soon")]),
 ("2", "Business sectors", [
  ("2.1", "Growing sectors: MilTech or SaaSpocalypse", "Two versions, one vocabulary: A · Ukraine’s defence tech boom · B · AI agents vs software · Sectors and industries · Research a company", "updated", "ready"),
  ("2.2", "The energy industry: AI eats electricity", "Data centres and nuclear power · Past Simple & Continuous · A short story · Games", "updated", "ready"),
  ("2.3", "Dealing with interruptions", "Video: Beata’s induction meeting · Interrupting politely · A meeting about AI and energy", "kept", "ready"),
  ("2.4", "Voice messages at work", "Voice or text: the rules · Leaving a clear message · Listening: voicemail", "updated", "ready"),
  ("2.5", "Writing: Action points", "Action points in Slack: the post and the thread · will & going to", "both", "ready", "Email with action points · will and going to"),
  ("W2", "Business workshop: Investing your money", "AI energy, defence tech or batteries? · Investor’s checklist · Review 2", "updated", "ready")]),
 ("3", "Projects", [
  ("3.1", "Project management", "Managing projects: Agile, sprints, Jira · Word building", "updated", "soon"),
  ("3.2", "Large-scale projects", "Comparatives & superlatives · Choosing the winning bid", "kept", "soon"),
  ("3.3", "Giving instructions", "Giving and responding to instructions, standing your ground", "kept", "soon"),
  ("3.4", "Updates and action", "Stand-ups and status updates · Jira board", "kept", "soon"),
  ("3.5", "Writing: Requesting an update", "Slack message / Jira comment requesting an update · (not) enough", "both", "soon", "Email requesting an update · (not) enough"),
  ("W3", "Business workshop: Prioritising a launch", "Understand priorities · Hold a project meeting", "updated", "soon")]),
 ("4", "Global markets", [
  ("4.1", "One size fits all?", "Global markets vocabulary · Adapt a product to a new market", "kept", "soon"),
  ("4.2", "Back to the office?", "Present Simple & Past Simple passive · Remote vs office work: Zoom, Slack, Notion, Jira · Extra: have something done", "updated", "ready"),
  ("4.3", "Managing conversations", "Changing the subject and staying on track · Video: Beata & Mateo", "kept", "ready"),
  ("4.4", "Building consensus", "Reaching agreement in meetings and async threads", "kept", "ready"),
  ("4.5", "Writing: Confirming an order", "Order confirmation in chat / CRM · Verbs + prepositions", "both", "ready", "Letter confirming an order · Verbs + prepositions"),
  ("W4", "Business workshop: Going global online", "Sell abroad via Etsy / Shopify · Choose a strategy", "updated", "soon")]),
 ("5", "Design and innovation", [
  ("5.1", "AI-powered products", "Technological innovation · Describing innovative products", "new", "soon"),
  ("5.2", "Product testing", "Present Perfect with just, already, yet · Beta and user testing", "updated", "soon"),
  ("5.3", "Managing information", "Asking open and closed questions · Feedback on presentations", "kept", "soon"),
  ("5.4", "Selling a product", "Features and benefits · A product demo", "kept", "soon"),
  ("5.5", "Writing: A product review", "App Store / G2 review · Order of adjectives", "both", "soon", "Product review · Order of adjectives"),
  ("W5", "Business workshop: Smart wearables", "Market research · Choose a product to develop", "updated", "soon")]),
 ("6", "Safety and security", [
  ("6.1", "Wellbeing at work", "Health and safety · Burnout, stress and work-life balance", "new", "soon"),
  ("6.2", "Cybersecurity at work", "Modals of obligation · Phishing, passwords, 2FA", "updated", "soon"),
  ("6.3", "Dealing with disagreement", "Explaining rules and requirements", "kept", "soon"),
  ("6.4", "Dealing with conflict", "Resolving a conflict in a team", "kept", "soon"),
  ("6.5", "Writing: Guidelines and warnings", "Security guidelines for remote staff in Notion · Linking words for time", "both", "soon", "Instructions and warnings for using equipment · Linking words for time"),
  ("W6", "Business workshop: Onboarding safely", "Risk assessment · A security report for new employees", "updated", "soon")]),
 ("7", "Customer service", [
  ("7.1", "Customer service in apps", "Customer service vocabulary · Design a premium service", "updated", "soon"),
  ("7.2", "Chatbots vs humans", "Verb + to-infinitive or -ing · AI in customer support", "new", "soon"),
  ("7.3", "Responding to customer concerns", "Customer complaints in chat support", "kept", "soon"),
  ("7.4", "Generating and presenting ideas", "Discussing and presenting ideas", "kept", "soon"),
  ("7.5", "Writing: A ‘thank you’ message", "Thank-you message to a client in chat or LinkedIn · some, any, all, most, no, none", "both", "soon", "External ‘thank you’ email · some, any, all, most, no, none"),
  ("W7", "Business workshop: Bad reviews online", "Dealing with angry customers · Turn failure into success", "updated", "soon")]),
 ("8", "Communication", [
  ("8.1", "Face to face or online?", "Digital communication · Communication survey", "updated", "soon"),
  ("8.2", "Too many notifications", "First & second conditional · Async communication and focus", "new", "soon"),
  ("8.3", "Closing a deal", "Trying to close a deal", "kept", "soon"),
  ("8.4", "Talking about priorities", "Prioritising tasks and the backlog", "kept", "soon"),
  ("8.5", "Writing: A short report", "Short summary in Notion, drafted with AI · Past Perfect Simple", "both", "soon", "Short report: introduction, findings, recommendations · Past Perfect Simple"),
  ("W8", "Business workshop: Communication in a distributed team", "Communication problems · Recommend improvements", "updated", "soon")]),
]
