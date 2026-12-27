"""A2 Unit 2 · Grammar reference 2.1, 2.2, 2.3 as short practice pages: the book rule (Grammar reference, p. 104 style),
a Ukrainian explanation, then practice from controlled to free. Item 0 = example. Office / IT contexts, no student names.
Usage: python3 build_a2_grammar_u2.py LESSONS_DIR [STUDENT_CODE] -> LESSONS_DIR/2-1/all/grammar.html, 2-2/..., 2-3/...
"""
import sys, os
from u2kit import *
ROOT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""


def ex0(t):
    return '<div class="row ex0"><i>0 %s</i></div>' % t


# ---------- 2.1 Things you can and can't count ----------
def g21():
    K, H = {}, {}
    box = ('<div class="gbox"><div class="gh">THINGS YOU CAN AND CAN’T COUNT</div><table>'
           '<tr><th></th><th>Countable (we can count: one, two…)</th><th>Uncountable (we can’t count)</th></tr>'
           '<tr><th>+</th><td>There are <b>some / a lot of</b> boxes.<br>We have <b>a few</b> laptops.</td><td>There is <b>some / a lot of</b> paper.<br>We have <b>a little</b> time.</td></tr>'
           '<tr><th>−</th><td>We don’t have <b>many</b> orders.<br>There aren’t <b>any</b> chairs.</td><td>We don’t have <b>much</b> space.<br>There isn’t <b>any</b> coffee.</td></tr>'
           '<tr><th>?</th><td><b>How many</b> monitors do you need? — <i>Over fifty.</i></td><td><b>How much</b> time do we have? — <i>About two hours. / Not much.</i></td></tr></table></div>')
    rl = rule("Відкрий: пояснення українською", "<ul><li><b>Countable</b> — можна порахувати: <i>a laptop, two laptops</i>. Має множину.</li>"
              "<li><b>Uncountable</b> — не рахуємо: <i>water, paper, time, money, information, software, equipment, furniture</i>. Без -s і без <i>a</i>.</li>"
              "<li><b>How many</b> + множина (<i>How many boxes?</i>) · <b>How much</b> + uncountable (<i>How much paper?</i>) і ціна (<i>How much is it?</i>).</li>"
              "<li>У запереченнях: <b>many / much</b>. У стверджувальних краще <b>a lot of</b>.</li></ul>", True)
    C1 = [("laptop", "C"), ("software", "U"), ("monitor", "C"), ("information", "U"), ("order", "C"), ("equipment", "U"), ("money", "U"), ("delivery", "C")]
    for i, (_, a) in enumerate(C1): K["a_%d" % (i + 1)] = [a]
    H["a"] = "Спробуй сказати «two …». Two laptops — так (C). Two softwares — ні (U). Information, equipment, money — завжди U."
    s1 = (bsec("Grammar reference 2.1") + box + rl + ins("1", "Countable (C) or uncountable (U)?", "Можна порахувати (C) чи ні (U)?") + ex0("water → U") +
          choose("a", K, [(w, ["C", "U"], a) for w, a in C1]))
    M2 = [("How ___ laptops do the new designers need?", ["many", "much"], "many"), ("How ___ is the delivery?", ["many", "much"], "much"),
          ("We don’t have ___ time before the meeting.", ["many", "much"], "much"), ("There aren’t ___ chairs in the meeting room.", ["many", "much"], "many"),
          ("We get ___ emails every day.", ["a lot of", "much"], "a lot of"), ("I need ___ information about the order.", ["some", "a"], "some"),
          ("Is there ___ coffee in the kitchen?", ["any", "many"], "any"), ("We have ___ monitors — only three.", ["a few", "a little"], "a few")]
    H["b"] = "many + множина (laptops, chairs), much + uncountable (time, the delivery price). a few + множина, a little + uncountable."
    s2 = (bsec("Grammar reference 2.1") + ins("2", "Choose the correct option.", "Обери правильне слово.") + ex0("How <b>much</b> paper do we have?") + choose("b", K, M2))
    Q3 = [("___ monitors do you need? — Over fifty.", ["How many"]), ("___ time do you need for the report? — About two hours.", ["How much"]),
          ("___ does the tablet cost? — €450.", ["How much"]), ("___ people work in your team? — Eight.", ["How many"]),
          ("___ space is there in the office? — Not much.", ["How much"]), ("___ orders do we have today? — Not many.", ["How many"])]
    H["c"] = "Подивись на слово після пропуску: monitors, people, orders → How many. time, space, cost → How much."
    s3 = (bsec("Grammar reference 2.1") + ins("3", "Complete the questions with <i>How much</i> or <i>How many</i>.", "Встав How much або How many.") +
          ex0("<b>How many</b> boxes do you need? — 400.") + gaps("c", K, Q3, 120))
    s4 = (bsec("Grammar reference 2.1", "Your turn") + ins("4", "Write four sentences about your office or your team. Use <i>a lot of, not much, not many, a few, a little, How much…?, How many…?</i>",
          "Напиши 4 речення про свій офіс або команду (можна про домашній офіс).") + ex0("We have a lot of meetings on Monday, but we don’t have much time for lunch.") +
          ta("w", "1 …\n2 …\n3 …\n4 …", 140) + '<div style="margin-top:18px">%s</div>' % (SELF % "I can use much, many, a lot of, How much and How many."))
    build(os.path.join(ROOT, "2-1/all/grammar.html"), "2.1", "Things you can and can’t count", "GRAMMAR REFERENCE",
          "Countable and uncountable nouns · much / many / a lot of / a few / a little · How much…? How many…?", "BP A2 2.1 Grammar reference · Grammar",
          CODE, [("1", s1), ("2", s2), ("3", s3), ("4", s4)], K, H, skills={"a": "grammar:Countable and uncountable", "b": "grammar:Countable and uncountable", "c": "grammar:Countable and uncountable"},
          footer="Business Partner A2, Grammar reference 2.1 (rule) · practice written for this course. ")


# ---------- 2.2 can / can't ----------
def g22():
    K, H = {}, {}
    box = ('<div class="gbox"><div class="gh">CAN / CAN’T</div><table>'
           '<tr><th>+</th><td>I / You / He / She / We / They <b>can</b> deliver on Monday.</td></tr>'
           '<tr><th>−</th><td>We <b>can’t (cannot)</b> deliver today.</td></tr>'
           '<tr><th>?</th><td><b>Can</b> you send the invoice today? — Yes, I <b>can</b>. / No, I <b>can’t</b>.</td></tr></table>'
           '<p>can + verb (no <i>to</i>, no <i>-s</i>): <i>She can <b>help</b>.</i> Not <s>She can helps</s> / <s>can to help</s>.</p></div>')
    rl = rule("Відкрий: пояснення українською", "<ul><li><b>can</b> = можу / можемо (це можливо). <b>can’t</b> = не можу / не можемо.</li>"
              "<li>Однакова форма для всіх: I can, she can, they can.</li><li>Після can — дієслово без to: <i>can deliver, can call</i>.</li>"
              "<li>Питання: <b>Can</b> на початок: <i>Can you deliver by Friday?</i> Коротка відповідь: <i>Yes, we can. / Sorry, we can’t.</i></li></ul>", True)
    INFO = card("🛒 <b>GearHub · what we can do</b><br>✅ next-day delivery in Kyiv · ✅ card or bank transfer · ✅ exchange in 30 days<br>"
                "❌ delivery on Sunday · ❌ cash · ❌ engraving a logo on laptops")
    C1 = [("GearHub ___ deliver the next day in Kyiv.", "can"), ("They ___ deliver on Sunday.", "can’t"), ("You ___ pay by card.", "can"),
          ("You ___ pay in cash.", "can’t"), ("Customers ___ exchange a product in 30 days.", "can"), ("They ___ put your logo on a laptop.", "can’t")]
    for i, (_, a) in enumerate(C1): K["a_%d" % (i + 1)] = [a]
    H["a"] = "✅ → can, ❌ → can’t. Подивись у картку."
    s1 = (bsec("Grammar reference 2.2") + box + rl + ins("1", "Look at the information. Choose <i>can</i> or <i>can’t</i>.", "Подивись картку і обери can або can’t.") + INFO +
          ex0("You <b>can</b> pay by bank transfer.") + choose("a", K, [(s.replace("___", "____"), ["can", "can’t"], a) for s, a in C1]))
    Q2 = [("you|Can|by|deliver|Friday", ["Can you deliver by Friday"]), ("can’t|We|today|the|send|invoice", ["We can’t send the invoice today", "We can't send the invoice today"]),
          ("help|Can|me|you|order|this|with", ["Can you help me with this order"]), ("can|She|the|call|supplier|tomorrow", ["She can call the supplier tomorrow"]),
          ("pay|I|Can|card|by", ["Can I pay by card"])]
    H["b"] = "Питання: Can + хто + дієслово. Твердження: хто + can / can’t + дієслово."
    s2 = (bsec("Grammar reference 2.2") + ins("2", "Put the words in order.", "Склади речення або питання.") + ex0("deliver / we / Monday / can / on → We can deliver on Monday.") + order_words("b", K, Q2))
    F3 = [("She can ___ (speak) English and Polish.", ["speak"]), ("Can you ___ (send) me the price list?", ["send"]),
          ("Can they deliver on Saturday? — No, they ___.", ["can’t", "can't", "cannot"]), ("Can I change the order? — Yes, you ___.", ["can"]),
          ("We ___ (not / take) cash, sorry.", ["can’t take", "can't take", "cannot take"]), ("___ he work from home on Friday? — Yes, he can.", ["Can"])]
    H["c"] = "Після can — дієслово без змін (speak, send). Коротка відповідь: Yes, you can. / No, they can’t."
    s3 = (bsec("Grammar reference 2.2") + ins("3", "Complete the sentences.", "Доповни: дієслово після can без змін; короткі відповіді.") + ex0("Can you <b>help</b> me? — Yes, I <b>can</b>.") + gaps("c", K, F3, 130))
    s4 = (bsec("Grammar reference 2.2", "Your turn") + ins("4", "What can and can’t your company (or your team) do for clients? Write four sentences.", "Напиши 4 речення: що твоя компанія / команда може і не може робити для клієнтів.") +
          ex0("We can make a website in four weeks, but we can’t start before February.") + ta("w", "1 …\n2 …\n3 …\n4 …", 140) +
          '<div style="margin-top:18px">%s</div>' % (SELF % "I can use can and can’t for possibility."))
    build(os.path.join(ROOT, "2-2/all/grammar.html"), "2.2", "can / can’t", "GRAMMAR REFERENCE", "can / can’t for possibility · questions and short answers",
          "BP A2 2.2 Grammar reference · Grammar", CODE, [("1", s1), ("2", s2), ("3", s3), ("4", s4)], K, H,
          skills={"a": "grammar:can / can’t", "b": "grammar:can / can’t", "c": "grammar:can / can’t"}, footer="Business Partner A2, Grammar reference 2.2 (rule) · practice written for this course. ")


# ---------- 2.3 there is / there are ----------
def g23():
    K, H = {}, {}
    box = ('<div class="gbox"><div class="gh">SAYING SOMETHING EXISTS</div><table>'
           '<tr><th></th><th>singular / uncountable</th><th>plural</th></tr>'
           '<tr><th>+</th><td><b>There is (There’s)</b> a printer. / <b>There is some</b> paper.</td><td><b>There are</b> two meeting rooms. / <b>There are some</b> chairs.</td></tr>'
           '<tr><th>−</th><td><b>There isn’t</b> a printer. / <b>There isn’t any</b> paper.</td><td><b>There aren’t any</b> chairs.</td></tr>'
           '<tr><th>?</th><td><b>Is there</b> a printer? <b>Is there any</b> paper? — Yes, there is. / No, there isn’t.</td><td><b>Are there any</b> chairs? — Yes, there are. / No, there aren’t.</td></tr></table></div>')
    rl = rule("Відкрий: пояснення українською", "<ul><li>«Є / немає» → <b>There is / There isn’t</b> (одна річ або uncountable) і <b>There are / There aren’t</b> (багато).</li>"
              "<li>some — у стверджувальних, any — у запереченнях і питаннях.</li><li>Не плутай: <i>There is a desk</i> (є стіл) ≠ <i>It is a desk</i> (це стіл).</li>"
              "<li>Коротка відповідь без <i>There’s</i>: <i>Yes, there is.</i> (не <s>Yes, there’s.</s>)</li></ul>", True)
    C1 = [("___ a new printer on the second floor.", ["There is", "There are"], "There is"), ("___ two meeting rooms in our office.", ["There is", "There are"], "There are"),
          ("___ some water in the fridge.", ["There is", "There are"], "There is"), ("___ some new chairs in the warehouse.", ["There is", "There are"], "There are"),
          ("___ any free desks today.", ["There isn’t", "There aren’t"], "There aren’t"), ("___ any paper in the printer.", ["There isn’t", "There aren’t"], "There isn’t")]
    H["a"] = "Дивись на слово після: printer, water, paper — is/isn’t. rooms, chairs, desks — are/aren’t."
    s1 = (bsec("Grammar reference 2.3") + box + rl + ins("1", "Choose the correct option.", "Обери правильний варіант.") + ex0("<b>There is</b> a kitchen on this floor.") +
          choose("a", K, [(s.replace("___", "____"), o, a) for s, o, a in C1]))
    Q2 = [("___ a parking space for visitors? — Yes, ___.", [["Is there"], ["there is"]]), ("___ any monitors in stock? — No, ___.", [["Are there"], ["there aren’t", "there aren't"]]),
          ("___ any coffee? — Yes, ___ some in the cupboard.", [["Is there"], ["there’s", "there's", "there is"]]),
          ("___ any problems with the order? — No, ___.", [["Are there"], ["there aren’t", "there aren't"]])]
    H["b"] = "Питання: Is there / Are there на початку. Відповідь: Yes, there is / are. No, there isn’t / aren’t."
    s2 = (bsec("Grammar reference 2.3") + ins("2", "Complete the questions and short answers.", "Доповни питання і короткі відповіді.") +
          ex0("<b>Is there</b> a lift? — Yes, <b>there is</b>.") + gaps("b", K, Q2, 120))
    T3 = card("🏢 <b>New office · checklist</b><br>✅ 12 desks · ✅ a kitchen · ✅ some plants · ❌ a printer · ❌ chairs (they come on Monday) · ❌ coffee")
    F3 = [("(desks) ___ twelve desks.", ["There are"]), ("(a kitchen) ___ a kitchen.", ["There is", "There's", "There’s"]),
          ("(a printer) ___ a printer.", ["There isn’t", "There isn't", "There is no", "There’s no", "There's no"]),
          ("(chairs) ___ any chairs yet.", ["There aren’t", "There aren't"]), ("(coffee) ___ any coffee.", ["There isn’t", "There isn't"]),
          ("(plants) ___ some plants.", ["There are"])]
    H["c"] = "✅ → There is / There are. ❌ → There isn’t / There aren’t (any)."
    s3 = (bsec("Grammar reference 2.3") + ins("3", "Look at the checklist. Write about the new office.", "Подивись чек-лист і напиши, що є і чого немає.") + T3 +
          ex0("(plants) There are some plants.").replace("There are some plants", "There are some plants") + gaps("c", K, F3[:5], 140))
    s4 = (bsec("Grammar reference 2.3", "Your turn") + ins("4", "Describe your office or your home office in five sentences. Use <i>there is / there are / there isn’t / there aren’t any</i>.",
          "Опиши свій офіс або домашнє робоче місце: 5 речень.") + ex0("There is a big monitor on my desk, but there isn’t a printer.") + ta("w", "…", 140) +
          '<div style="margin-top:18px">%s</div>' % (SELF % "I can say what there is and what there isn’t."))
    build(os.path.join(ROOT, "2-3/all/grammar.html"), "2.3", "Saying something exists", "GRAMMAR REFERENCE", "there is / there are · some / any · questions and short answers",
          "BP A2 2.3 Grammar reference · Grammar", CODE, [("1", s1), ("2", s2), ("3", s3), ("4", s4)], K, H,
          skills={"a": "grammar:there is / there are", "b": "grammar:there is / there are", "c": "grammar:there is / there are"},
          footer="Business Partner A2, Grammar reference 2.3 (rule) · practice written for this course. ")


g21(); g22(); g23()
