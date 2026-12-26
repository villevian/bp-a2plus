"""A2 Unit 8 Review drill for Pavlo: the most useful chunks from 8.1–8.4 (job interview from first contact to the next step). Format as coll_8_1."""
import coll_8_1, coll_8_2, coll_8_3, coll_8_4
PICK = {
 coll_8_1: ["meet deadlines", "express ideas clearly", "work with development teams", "analyse data", "draw conclusions", "make a decision", "a can-do attitude", "fit in with the team", "complete a course", "improve my skills in development"],
 coll_8_2: ["essential skills", "two years’ experience in", "the best person for the job", "meet the requirements", "Have you ever worked with…?"],
 coll_8_3: ["be responsible for", "my biggest achievement", "technical skills", "soft skills", "since then"],
 coll_8_4: ["apply for a job", "my biggest strength", "deal with a problem", "write code to reproduce the issue", "confirm the bug", "provide the details to the developers", "collaborate with the development team", "You’re breaking up.", "get back to you", "What’s the next step?"]}
C = []
for mod, names in PICK.items():
    by = {c[0]: c for c in mod.C}
    for n in names:
        c = by[n]; C.append(c[:7] + ("8.%s · %s" % ({coll_8_1: "1", coll_8_2: "2", coll_8_3: "3", coll_8_4: "4"}[mod], c[7]),))
