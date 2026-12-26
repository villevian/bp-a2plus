"""A2 8.2 Pavlo: job requirements and choosing the best candidate (ShopFlow through-line). Drill data, same format as coll_8_1:
(chunk, ipa (British), ukr, example, match-left, match-right, gap-word, group)."""
C = [
 ("advertise a vacancy", "/ˈædvətaɪz ə ˈveɪkənsi/", "розмістити вакансію", "ShopFlow advertised a vacancy for a Junior C# Developer.", "advertise", "a vacancy", "vacancy", "Job requirements"),
 ("the best candidate", "/ðə best ˈkændɪdət/", "найкращий кандидат", "Karen wants to find the best candidate.", "the best", "candidate", "candidate", "Job requirements"),
 ("essential skills", "/ɪˈsenʃl skɪlz/", "обов’язкові навички", "C# and SQL are essential skills for this job.", "essential", "skills", "essential", "Job requirements"),
 ("useful but not essential", "/ˈjuːsfl bət nɒt ɪˈsenʃl/", "бажано, але не обов’язково", "A degree is useful but not essential.", "useful but", "not essential", "useful", "Job requirements"),
 ("a degree in computer science", "/ə dɪˈɡriː ɪn kəmˈpjuːtə ˈsaɪəns/", "диплом з комп’ютерних наук", "She has a degree in computer science.", "a degree", "in computer science", "degree", "Job requirements"),
 ("two years’ experience in", "/tuː jɪəz ɪkˈspɪəriəns ɪn/", "дворічний досвід у", "He has two years’ experience in tech support.", "two years’", "experience in", "experience", "Job requirements"),
 ("good qualifications", "/ɡʊd ˌkwɒlɪfɪˈkeɪʃnz/", "хороша кваліфікація", "All three candidates have good qualifications.", "good", "qualifications", "qualifications", "Job requirements"),
 ("choose a candidate", "/tʃuːz ə ˈkændɪdət/", "обрати кандидата", "Can you choose three candidates for the interview?", "choose", "a candidate", "choose", "Choosing"),
 ("the best person for the job", "/ðə best ˈpɜːsn fə ðə dʒɒb/", "найкраща людина на цю посаду", "I think Olena is the best person for the job.", "the best person", "for the job", "person", "Choosing"),
 ("a technical interview", "/ə ˈteknɪkl ˈɪntəvjuː/", "технічна співбесіда", "On Monday he has a technical interview.", "a technical", "interview", "technical", "Choosing"),
 ("work for an online shop", "/wɜːk fər ən ˌɒnlaɪn ˈʃɒp/", "працювати на інтернет-магазин", "He has worked for an online shop for two years.", "work for", "an online shop", "online", "Choosing"),
 ("travel for work", "/ˈtrævl fə wɜːk/", "їздити у відрядження", "She has travelled for work to Poland.", "travel", "for work", "travelled", "Choosing"),
 ("Have you ever worked with…?", "/hæv ju ˈevə wɜːkt wɪð/", "Ти колись працював з…?", "Have you ever worked with Azure?", "Have you ever", "worked with…?", "ever", "Present Perfect"),
 ("I’ve never used it", "/aɪv ˈnevə juːzd ɪt/", "я ніколи цим не користувався", "No, I’ve never used it, but I can learn fast.", "I’ve never", "used it", "never", "Present Perfect"),
 ("meet the requirements", "/miːt ðə rɪˈkwaɪəmənts/", "відповідати вимогам", "Two candidates meet all the requirements.", "meet", "the requirements", "requirements", "Choosing"),
]
