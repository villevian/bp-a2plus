"""A2 Review 2 — the book's Review 2 page one to one (Vocabulary 1, 2A–B · Grammar 3, 4, 5 · Functional language 6A–B), then a final
speaking round over the whole unit. Answers from the book items. (Separate from the 28.12 2.1–2.2 review.)
Usage: python3 build_a2_review_u2b.py OUT.html [STUDENT_CODE]
"""
import sys
from u2kit import *
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
K, H = {}, {}

V1 = [("The transport company doesn’t make ___ on Sundays.", ["deliveries", "orders", "suppliers"], "deliveries"),
      ("Customers can ___ their food on our website or app.", ["deliver", "order", "supply"], "order"),
      ("Our company ___ printers and other office equipment.", ["deliveries", "orders", "supplies"], "supplies"),
      ("They ___ the products to our warehouse yesterday.", ["delivered", "ordered", "supplied"], "delivered"),
      ("We work with hundreds of ___ in twenty-five different countries.", ["delivers", "orders", "suppliers"], "suppliers"),
      ("The supermarket placed a big ___ for fresh bananas.", ["delivery", "order", "supply"], "order")]
H["a"] = "make deliveries · order food · a company supplies · deliver to a warehouse · suppliers = компанії-постачальники · place an order."
s1 = bsec("Vocabulary") + ins("1", "Choose the correct word to complete the sentences.", "Обери правильне слово.") + choose("a", K, [(s.replace("___", "____"), o, a) for s, o, a in V1])

W2 = [("can|help|How|you|I", ["How can I help you"]), ("office desks|I’d|some|like to|order", ["I’d like to order some office desks", "I'd like to order some office desks"]),
      ("you|Do|have|product reference number|the", ["Do you have the product reference number"]), ("small boxes|do|many|need|How|you", ["How many small boxes do you need"]),
      ("are|How|large boxes|the|much", ["How much are the large boxes"]), ("does|delivery|much|How|cost", ["How much does delivery cost"]),
      ("you|by Monday|Can|morning|deliver", ["Can you deliver by Monday morning"])]
H["b"] = "Питання: питальне слово + допоміжне (can / do / does / are) + хто + дієслово."
s2 = bsec("Vocabulary") + ins("2A", "Put the words in the correct order to make questions.", "Склади питання.") + order_words("b", K, W2)

P2B = [(q[1][0] + "?", r) for q, r in zip(W2, ["I’d like to order some of your boxes.", "Yes, of course. How many would you like?", "Yes, I have it here. It’s JX12045GE.",
                                              "I’d like to order 5,000, please.", "One euro each, or ten for €8.50.", "It’s free of charge for orders over €100.00.",
                                              "I’m very sorry, we can’t deliver until Tuesday."])]
ORD = [4, 3, 2, 0, 6, 5, 1]   # a one euro, b 5,000, c JX..., d boxes, e Tuesday, f free, g yes of course
H["c"] = "How can I help you? → I’d like to order… · How much…? → ціна · Can you…? → I’m sorry, we can’t…"
s3 = bsec("Vocabulary") + ins("B", "Match the questions (1–7) in Exercise 2A with the responses (a–g).", "З’єднай питання з відповідями.") + match2("c", K, P2B, ORD, ("Questions", "Responses"), "a–g")
for k in [x for x in K if x.startswith("c_")]: K[k] = [K[k][0], K[k][0].lower()]

G3 = [("We don’t have ___ orders today.", "many"), ("How ___ time do we have for the meeting?", "much"), ("Do you have ___ work this week?", "much"),
      ("How ___ does this smartphone cost?", "much"), ("Do you have ___ customers in this country?", "many"), ("How ___ people are in the office today?", "many"),
      ("We don’t get ___ deliveries at the weekend.", "many"), ("The store doesn’t have ___ fresh food on Friday.", "much")]
H["d"] = "many + множина (orders, customers, people, deliveries); much + uncountable (time, work, food) і ціна (How much does it cost?)."
s4 = bsec("Grammar") + ins("3", "Complete the sentences with <i>much</i> or <i>many</i>.", "Встав much або many.") + choose("d", K, [(s.replace("___", "____"), ["much", "many"], a) for s, a in G3])

G4 = [("We are expecting ___ deliveries this morning.", ["a", "any", "some"], "some"), ("She has ___ of meetings this week.", ["a lot", "any", "some"], "a lot"),
      ("We don’t have ___ suppliers in that country.", ["a", "any", "some"], "any"), ("I have ___ important work to finish.", ["a", "any", "some"], "some"),
      ("He doesn’t have ___ time to visit the client today.", ["any", "a lot", "some"], "any"), ("They sell ___ of food to the European market.", ["a lot", "any", "some"], "a lot")]
H["e"] = "some — у стверджувальних; any — у запереченнях; a lot + of."
s5 = bsec("Grammar") + ins("4", "Choose the correct option.", "Обери правильний варіант.") + choose("e", K, [(s.replace("___", "____"), o, a) for s, o, a in G4])

G5 = [("___ any paper in the photocopier?", ["Is there"]), ("___ a lot of people in the canteen.", ["There are"]), ("___ any coffee. Can you buy some?", ["There isn’t", "There isn't"]),
      ("___ any cold water in the fridge?", ["Is there"]), ("___ many deliveries today.", ["There aren’t", "There aren't"]), ("___ a problem in the warehouse.", ["There is", "There’s", "There's"]),
      ("___ any refunds on orders?", ["Are there"]), ("___ much time to prepare the order.", ["There isn’t", "There isn't"])]
H["f"] = "Знак питання → Is there / Are there. any/many/much у реченні без питання → заперечення: There isn’t / There aren’t."
s6 = bsec("Grammar") + ins("5", "Complete the sentences with the correct form of <i>there is / there are</i>.", "Встав правильну форму there is / there are (+, −, ?).") + gaps("f", K, G5, 130)

F6 = [("How ___ offices are ___?", [["many"], ["there"]]), ("How ___ days ___ you need a cleaner?", [["many"], ["do"]]), ("What ___ you want the designer to do?", [["do"]]),
      ("How ___ time does the engineer need?", [["much"]]), ("What time ___ you want the consultant to come?", [["do"]]), ("How ___ is that?", [["much"]]),
      ("___ the price include VAT?", [["Does"]]), ("___ ___ a place for the equipment?", [["Is"], ["there"]]), ("When ___ the caterers start?", [["can"]])]
F6 = [(s, a if len(a) > 1 else a[0]) for s, a in F6]
H["g"] = "Фрази з уроку 2.4: How many…are there? · How many days do you need…? · What do you want… to do? · Does the price include…? · Is there a place…? · When can…?"
s7 = bsec("Functional language") + ins("6A", "Complete the sentences for making agreements about a service.", "Доповни питання для домовленості про послугу.") + gaps("g", K, F6, 90)
SC = ["S", "S", "S", "C", "S", "C", "C", "S", "C"]
for i, a in enumerate(SC): K["h_%d" % (i + 1)] = [a]
H["h"] = "Компанія питає клієнта: скільки кімнат, днів, що зробити, коли прийти, де місце. Клієнт питає: скільки часу, скільки коштує, чи включено VAT, коли почнуть."
s8 = (bsec("Functional language") + ins("B", "Who asks questions 1–9 in Exercise 6A, the Service Representative (S) or the Client (C)?", "Хто питає: представник компанії (S) чи клієнт (C)?") +
      "".join('<div class="row">%d %s &nbsp; %s%s</div>' % (i + 1, q, radios("h_%d" % (i + 1), [("S", "S"), ("C", "C")]), fb("h_%d" % (i + 1)))
              for i, q in enumerate(["How many offices are there?", "How many days do you need a cleaner?", "What do you want the designer to do?", "How much time does the engineer need?",
                                     "What time do you want the consultant to come?", "How much is that?", "Does the price include VAT?", "Is there a place for the equipment?", "When can the caterers start?"])) + ctl("h", "chkRad"))

s9 = (bsec("Your turn to speak", "Unit 2 in four calls") + ins("7", "Four short situations from the whole unit. Your teacher is the other person. No notes!", "Чотири коротких ситуації з усього юніту. Вчителька — інша людина. Без нотаток!") +
      '<div class="role r1"><b>1 · Order (2.1–2.2).</b> Call a supplier and order 4 monitors and 4 drawing tablets for new designers. Ask the price, delivery and the total.</div>'
      '<div class="role r2"><b>2 · Answer an enquiry (2.3).</b> You work for a tech shop. A customer asks: discounts? delivery charges? returns? Answer with <i>there is / there are</i>.</div>'
      '<div class="role r1"><b>3 · Agreement (2.4).</b> Agree a cleaning service for your office: tasks, days, time, price, start date.</div>'
      '<div class="role r2"><b>4 · Event (Workshop 2).</b> Order food for a team lunch for 15 people. Ask about vegetarian options and a discount.</div>' +
      '<div style="margin-top:18px">%s</div>' % (SELF % "I can order, answer an enquiry and agree a service in English. How well can you do Unit 2 now?"))

secs = [("1", s1), ("2A", s2), ("2B", s3), ("3", s4), ("4", s5), ("5", s6), ("6A", s7), ("6B", s8), ("Speak", s9)]
build(OUT, "2.5", "Review 2", "UNIT REVIEW", "Unit 2 review: orders and deliveries · much / many · some / any · there is / there are · making agreements.",
      "BP A2 2.5 Review 2 · Unit review", CODE, secs, K, H, None, "", {"a": "vocabulary", "b": "vocabulary", "c": "vocabulary", "d": "grammar:Countable and uncountable",
      "e": "grammar:Countable and uncountable", "f": "grammar:there is / there are", "g": "vocabulary", "h": "vocabulary"},
      footer="Business Partner A2, Review 2 (book items) © Pearson 2020. ")
