"""Maryna's 'My vocabulary' list: the A2 lessons she has (1.2–2.3, plus the 7.x / 8.x lists that were already on her page),
with words added from her own lessons. 28.12 (Vale in the lesson): fit / suit go into her dictionary, and response.
Build: python3 build_vocab.py OUT vocab_maryna A2 CODE "#3b7dd8" "#e3eefb" "#2a5fb0"  (then keep the dashboard bar + title, see make_maryna_vocab.sh)."""
import copy
from vocab_a2 import VOCAB as _V
KEEP = ["1.2", "1.4", "1.5", "2.1", "2.2", "2.3", "7.2", "7.3", "7.4", "8.1"]
EXTRA = {"2.3": ("From our lesson 28.12", [
  ("fit", "підходити за розміром; влазити; вписуватися", "the right size or shape; there is space for it (objective)", "These shoes don’t fit. · It doesn’t fit our budget. · I don’t fit in."),
  ("suit", "личити, пасувати; влаштовувати", "it looks good on you or it is right for you (subjective)", "Green doesn’t suit me. · Does Wednesday suit you? · This dress fits, but it doesn’t suit her."),
  ("a response", "відповідь, реакція", "an answer or a reaction (no answer is a response too)", "In response to your inquiry, there are two ways to return your order."),
  ("attach", "прикріпити (файл)", "add a file to an email or a Slack message", "Please find attached a map of our pick-up points."),
  ("charge", "брати плату; плата", "ask money for a service; a charge = the money you pay", "How much do you charge? · There is a delivery charge."),
  ("change", "змінити", "make something different (not charge!)", "There is some time to change or cancel your order."),
  ("give back · call back · send back · get back · take back", "віддати · передзвонити · відіслати · отримати · забрати назад", "back = to the place or person it came from", "You didn’t call me back. · You can send it back free of charge."),
  ("a pick-up point", "пункт видачі", "a place where you collect or return parcels", "You can take the tablet to a GearHub pick-up point."),
  ("a way", "шлях; спосіб", "a road, or a method", "There are two ways you can return your order."),
  ("FAQ · FYI · ASAP", "часті питання · до відома · якомога швидше", "frequently asked questions · for your information · as soon as possible", "Please write to support in the chat ASAP.")])}
VOCAB = []
for num, title, groups in _V:
    if num not in KEEP: continue
    groups = copy.deepcopy(groups)
    if num in EXTRA: groups.append(EXTRA[num])
    VOCAB.append((num, title, groups))
