"""IPA transcriptions (British English, Cambridge/Oxford style) for vocabulary cards and the vocab trainer.
Key = the headword exactly as in vocab_*.py. Add new words here when a lesson is built."""
IPA = {
 # 8.1 Work experience
 "good communication skills": "/ɡʊd kəˌmjuːnɪˈkeɪʃn skɪlz/",
 "IT skills": "/ˌaɪ ˈtiː skɪlz/",
 "language skills": "/ˈlæŋɡwɪdʒ skɪlz/",
 "analytical": "/ˌænəˈlɪtɪkl/",
 "solve problems": "/sɒlv ˈprɒbləmz/",
 "meet deadlines": "/miːt ˈdedlaɪnz/",
 "organised": "/ˈɔːɡənaɪzd/",
 "team worker": "/ˈtiːm ˌwɜːkə/",
 "motivated": "/ˈməʊtɪveɪtɪd/",
 "hard-working": "/ˌhɑːd ˈwɜːkɪŋ/",
 "reliable": "/rɪˈlaɪəbl/",
 "a positive attitude": "/ə ˈpɒzətɪv ˈætɪtjuːd/",
 "decisive": "/dɪˈsaɪsɪv/",
 "Have you ever …?": "/hæv juː ˈevə/",
 "I’ve worked …": "/aɪv ˈwɜːkt/",
 "I’ve never …": "/aɪv ˈnevə/",
 "How many … have you …?": "/haʊ ˈmeni … həv juː/",
 "hard skills": "/ˈhɑːd skɪlz/", "soft skills": "/ˈsɒft skɪlz/", "transferable skills": "/trænsˈfɜːrəbl skɪlz/",
 "critical thinking": "/ˌkrɪtɪkl ˈθɪŋkɪŋ/", "creativity": "/ˌkriːeɪˈtɪvəti/", "collaboration": "/kəˌlæbəˈreɪʃn/",
 "self-management": "/ˌself ˈmænɪdʒmənt/", "leadership": "/ˈliːdəʃɪp/", "digital skills": "/ˌdɪdʒɪtl ˈskɪlz/",
 "upskill": "/ˈʌpskɪl/", "lifelong learning": "/ˌlaɪflɒŋ ˈlɜːnɪŋ/", "a certificate": "/ə səˈtɪfɪkət/",
 "a bootcamp": "/ə ˈbuːtkæmp/", "employable": "/ɪmˈplɔɪəbl/",
}
def ipa(word): return IPA.get(word, "")
