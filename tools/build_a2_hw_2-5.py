"""A2 Business workshop 2 — homework: plan a team event in an IT company (Bloom ascending, ends with speaking). No added listening,
no ready answers for open tasks. No student names.
Usage: python3 build_a2_hw_2-5.py OUT.html [STUDENT_CODE]
"""
import sys
from u2kit import *
import vcard
from vocab_a2 import lesson
OUT = sys.argv[1]; CODE = sys.argv[2] if len(sys.argv) > 2 else ""
VOC, VJS = vcard.build(lesson("2.5")[1], ACC, ACC2, DARK, show_uk=True)
K, H = {}, {}

W1 = [("Each sandwich ___ serves six people.", ["platter"]), ("We want small party food: ___ for forty people.", ["canapés", "canapes"]),
      ("Two people in our team don’t eat meat. Are there any ___ options?", ["vegetarian", "vegan"]), ("The ___ order is £30. You can’t order for £20.", ["minimum"]),
      ("Order before 1.30 p.m. for ___-day delivery.", ["next"]), ("We’d like to ___ the release of our new app with a party.", ["celebrate"])]
H["a"] = "Слова з воркшопу: platter, canapés, vegetarian, minimum, next, celebrate."
s1 = (bsec("1 · Remember", "Words") + ins("1", "Complete the sentences.", "Встав слово з воркшопу.") +
      card('<div class="words"><span>platter</span><span>canapés</span><span>vegetarian</span><span>minimum</span><span>next</span><span>celebrate</span></div>') + gaps("a", K, W1, 120))

MENU = ('<div class="cat"><div><b>🍕 Pizza box — £18</b>One box serves four people. Vegetarian and vegan pizzas available.</div><div><b>🌯 Wrap platter — £22</b>Ten wraps per platter.</div>'
        '<div><b>🥗 Salad bowl — £9 per person</b></div><div><b>🚚 Delivery</b>£12 · free for orders over £150 · no deliveries on Sunday · 10% discount for orders over £300</div></div>')
T2 = [("A pizza box serves six people.", "F"), ("There are vegan pizzas.", "T"), ("Delivery is free for a £200 order.", "T"), ("They deliver on Sunday.", "F"),
      ("There is a discount for a £350 order.", "T"), ("There are twelve wraps on a platter.", "F")]
for i, (_, a) in enumerate(T2): K["b_%d" % (i + 1)] = [a]
H["b"] = "Дивись цифри: four people, ten wraps, free over £150, 10% over £300."
s2 = (bsec("2 · Understand", "A caterer’s menu") + ins("2", "Read the menu of SliceBox Catering. True (T) or false (F)?", "Прочитай меню кейтерингу. Правда чи ні?") + MENU +
      choose("b", K, [(q, ["T", "F"], a) for q, a in T2]))

K["c_1"] = ["72", "£72"]; K["c_2"] = ["66", "£66"]; K["c_3"] = ["0", "£0", "free"]; K["c_4"] = ["138", "£138"]
H["c"] = "16 людей : 4 = 4 коробки піци × £18. 3 платери × £22. Разом < £150 → доставка £12! Перевір ще раз 3 і 4."
K["c_3"] = ["12", "£12"]; K["c_4"] = ["150", "£150"]
H["c"] = "16 людей : 4 = 4 коробки × £18 = ? · 3 × £22 = ? · Разом без доставки = £138 — це менше за £150, тож доставка £12."
s3 = (bsec("3 · Apply", "Count the order") + ins("3", "Your team has sixteen people. You order pizza for everyone and three wrap platters. Count the cost.", "Порахуй замовлення для команди з 16 людей.") +
      '<div class="row">Pizza boxes for sixteen people: £ %s%s</div><div class="row">Three wrap platters: £ %s%s</div><div class="row">Delivery: £ %s%s</div><div class="row">Total: £ %s%s</div>' %
      (inp("c_1", 80), fb("c_1"), inp("c_2", 80), fb("c_2"), inp("c_3", 80), fb("c_3"), inp("c_4", 80), fb("c_4")) + ctl("c"))

E4 = [("Firstly, ___ there any vegan pizzas?", ["are"]), ("How ___ people does one box serve?", ["many"]), ("How ___ does delivery cost?", ["much"]),
      ("___ there a discount for large orders?", ["Is"]), ("Can you ___ at 12.30 on Friday?", ["deliver"]), ("Please ___ me know the total cost.", ["let"])]
H["d"] = "Питання як у листі Аніти: are there / How many / How much / Is there. Let me know — повідом мені."
s4 = (bsec("4 · Analyse", "Build the enquiry") + ins("4", "Complete the questions for an enquiry to SliceBox.", "Доповни питання для листа-запиту в кейтеринг.") + gaps("d", K, E4, 100))

CHK = ("✅ <b>Checklist:</b> <i>Dear Sir/Madam,</i> · why you write (event, date, time, number of people) · <b>four</b> questions (are there / is there / how many / how much) · "
       "<i>Please let me know…</i> · <i>Regards,</i> + your name and company")
s5 = (bsec("5 · Create", "Your enquiry") + ins("5", "Your IT company celebrates a new product launch on Friday at 1 p.m. (20 people). Write an enquiry to SliceBox Catering (6–8 sentences).",
      "Напиши лист-запит у кейтеринг для свята запуску продукту у твоїй компанії: 20 людей, п’ятниця, 13:00.") + card(CHK) + ta("w", "Dear Sir/Madam, …", 180))

s6 = (bsec("6 · Your turn to speak") + ins("6", "Record a voice message (45–60 seconds) and send it to your teacher.", "Запиши голосове 45–60 секунд.") +
      card("🎙 You call SliceBox. Order food for your team event: say who you are, the day, time and number of people, what you want (pizza / wraps / salad), ask about vegetarian food, delivery and a discount, and ask for the total."
           "<br>Start: <i>“Hello, this is … from … . I’d like to place an order for Friday.”</i>") +
      '<div class="row">Did you send the voice message? %s</div>' % radios("v_done", [("yes", "Yes, I did"), ("not yet", "Not yet")]) +
      '<div style="margin-top:18px">%s</div>' % (SELF % "I can plan food for a team event: write an enquiry and order on the phone."))

secs = [("1", s1), ("2", s2), ("3", s3), ("4", s4), ("5", s5), ("6", s6)]
build(OUT, "2.5", "Business workshop 2: Planning a team event", "HOMEWORK", "Plan food for a team event: read a menu, count the cost, write an enquiry, order by phone.",
      "BP A2 2.5 Planning a work party · Homework", CODE, secs, K, H, VOC, VJS, {"a": "vocabulary", "b": "reading", "d": "grammar:there is / there are"},
      footer="Business Partner A2, Business workshop 2 — homework written for this course. ")
