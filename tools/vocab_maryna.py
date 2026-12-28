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
  ("be a good fit (for)", "добре підходити (команді, ролі)", "the right person or thing for a team or a job", "The candidate is a good fit for our team."),
  ("fit the budget · fit the requirements", "вписуватися в бюджет · відповідати вимогам", "match the money limit or the rules", "This solution fits our budget."),
  ("suit someone’s needs", "відповідати чиїмось потребам", "work well for what someone needs", "We need a solution that suits our clients’ needs."),
  ("just a heads-up", "хочу завчасно попередити", "a short warning before something happens", "Just a heads-up: the meeting is at 9 tomorrow."),
  ("keep someone in the loop", "тримати когось у курсі", "give someone the news as things happen", "I’ll keep you in the loop."),
  ("an enquiry · to enquire", "запит · запитувати", "a question to a company (US: inquiry)", "I’d like to make an enquiry about your services."),
  ("handle enquiries", "опрацьовувати запити", "answer customers’ questions as your job", "Who handles customer enquiries in your company?"),
  ("a request · a query", "прохання · уточнювальне питання", "request = ask for something; query = a question that needs checking", "a refund request · a billing query"),
  ("an attachment", "вкладення, прикріплений файл", "a file you send with an email or a message", "I can’t open the attachment."),
  ("respond to", "відповідати на, реагувати на", "always with to", "We aim to respond to enquiries within 24 hours."),
  ("a prompt response", "оперативна відповідь", "a quick answer", "Thank you for your prompt response."),
  ("response time", "час відповіді", "how long it takes to answer", "What is an acceptable response time in your industry?"),
  ("Please find attached …", "у вкладенні … / до листа додаю …", "a formal line when you send a file (neutral: I’ve attached …)", "Please find attached the updated proposal."),
  ("for your review · as discussed · as agreed", "для розгляду · як обговорювали · як домовлялися", "short endings when you send a file", "I’ve attached the report for your review, as discussed."),
  ("FAQ · FYI · ASAP", "часті питання · до відома · якомога швидше", "frequently asked questions · for your information · as soon as possible", "Please write to support in the chat ASAP.")])}
VOCAB = []
for num, title, groups in _V:
    if num not in KEEP: continue
    groups = copy.deepcopy(groups)
    if num in EXTRA: groups.append(EXTRA[num])
    VOCAB.append((num, title, groups))
