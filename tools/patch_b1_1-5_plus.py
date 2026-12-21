"""Taras B1 1.5 -> B1+ : richer Daniel messages, Level up phrase bank, 3B i-l, longer writing, B1+ call phrases."""
import re,json,sys
for P in sys.argv[1:]:
    s=open(P).read()
    if 'Level up (B1+)' in s: print("skip",P); continue
    def rep(a,b,need=True):
        global s
        if a not in s:
            assert not need,("missing",P,a[:70]); return
        s=s.replace(a,b)
    # Daniel A
    rep("Hi everyone 👋 I’m Daniel, I’ve just joined Northwind as QA Lead in the Platform team. Before this I spent five years at a fintech startup in Lagos, where I built our test automation from scratch. I’m really excited to be here – and slightly nervous about remembering 40 new names 😅 Outside work I’m a pretty serious runner. If you’re into running or test automation, feel free to DM me! ☕",
        "Hi everyone 👋 I’m Daniel – I’ve just joined Northwind as QA Lead in the Platform team. Before this I spent five years at a fintech startup in Lagos, where I built our test automation from scratch and grew the QA team from one person to six. I’m really excited to be here, although I’m slightly nervous about remembering 40 new names 😅 I’m still finding my feet, so bear with me if I ask a lot of questions. Outside work I’m a pretty serious runner – currently training for my first marathon. If you’re into running or test automation, feel free to DM me! ☕")
    # Daniel B
    rep("I’m responsible for test automation for the patient app, so I think we’ll be working quite closely on the release plan.<br>Would you have 20 minutes for a quick call this week or next? I’d really appreciate your view on the priorities for Q1.<br>Thanks in advance – I look forward to working with you.",
        "I’ll be responsible for test automation for the patient app, which means we’ll probably be working quite closely on the release plan.<br>Would you have 20 minutes for a quick call this week or next? I’d really appreciate your view on the priorities for Q1, and I’d love to pick your brain about what has worked well in previous releases.<br>No rush at all – I know it’s a busy time. Thanks in advance, and I look forward to working with you.")
    # Daniel C
    rep("I’ve read the thread and I’m fairly sure the bug is in the date filter, not in the API. I’ll add the test cases and update the ticket by Thursday. Please let me know if anything is missing.",
        "Having gone through the thread and the logs, I’m fairly sure the bug is in the date filter rather than in the API – it only appears when the server time passes midnight UTC. I’ll add the test cases and update the ticket by Thursday. In the meantime, please let me know if I’ve missed anything. I’ll keep you posted.")
    # 2C model answers
    rep("b) 1 name + new role and team · 2 background (five years at a fintech startup, built test automation)","b) 1 name + new role and team · 2 background (five years at a fintech startup, built test automation, grew the team to six)",False)
    rep("4 life outside work (a runner) + an invitation to DM him.","4 life outside work (a runner, training for a marathon) + an invitation to DM him. Bonus: “I’m still finding my feet, so bear with me” – he asks for patience in a friendly way.",False)
    rep("Polite: “Mark suggested I get in touch”, “Would you have…?”, “I’d really appreciate…”, “Thanks in advance”.","Also to pick her brain about previous releases. Polite: “Mark suggested I get in touch”, “Would you have…?”, “I’d really appreciate…”, “I’d love to pick your brain…”, “No rush at all”, “Thanks in advance”.",False)
    rep("d) 1 he took over the ticket from Sam (and why) · 2 what he thinks the problem is · 3 what he’ll do next and by when.","d) 1 he took over the ticket from Sam (and why) · 2 what he thinks the problem is and why (“Having gone through the logs…”) · 3 what he’ll do next and by when (+ “I’ll keep you posted”).",False)
    # Level up box after the Slack table note
    LV=('<div class="card" style="background:#f4f6ff;border-left:4px solid #5b5fc7;margin-top:14px"><b>⬆ Level up (B1+)</b> — phrases that make you sound natural, not textbook. All of them are in Daniel’s messages.'
        '<table style="border-collapse:collapse;margin-top:6px;font-size:15.5px">'
        '<tr><td style="padding:3px 14px 3px 0"><b>I’m still finding my feet.</b></td><td>I’m new and still learning how things work here.</td></tr>'
        '<tr><td style="padding:3px 14px 3px 0"><b>Bear with me if …</b></td><td>Please be patient with me if …</td></tr>'
        '<tr><td style="padding:3px 14px 3px 0"><b>I’d love to pick your brain about …</b></td><td>I’d like to ask for your expert ideas on …</td></tr>'
        '<tr><td style="padding:3px 14px 3px 0"><b>No rush at all.</b></td><td>You don’t need to answer quickly.</td></tr>'
        '<tr><td style="padding:3px 14px 3px 0"><b>Having gone through …, I …</b></td><td>After I checked / read …, I … (sounds professional in Jira)</td></tr>'
        '<tr><td style="padding:3px 14px 3px 0"><b>… rather than …</b></td><td>not A, but B: <i>in the filter rather than in the API</i></td></tr>'
        '<tr><td style="padding:3px 14px 3px 0"><b>I’ll keep you posted.</b></td><td>I’ll send you updates.</td></tr>'
        '<tr><td style="padding:3px 14px 3px 0"><b>Happy to jump on a call.</b></td><td>I’m ready to talk on a call.</td></tr></table></div>')
    rep("Informal does not mean careless: no <i>ur, smth, lol</i>, one or two emoji.</p></div>","Informal does not mean careless: no <i>ur, smth, lol</i>, one or two emoji.</p></div>"+LV)
    # 3B new items
    NEW=''.join(f'<div class="row">{l}) {pre} <input class="g" data-k="f3b_{n}" style="width:120px" placeholder="…"> {post}<div class="fb" id="fb_f3b_{n}"><span class="h"></span></div></div>'
        for n,l,pre,post in [(9,"i","I’m still finding my","– it’s only my second day."),(10,"j","I’d love to pick your","about the release process."),(11,"k","No","at all – reply when you have a minute."),(12,"l","I’ll keep you","on the ticket.")])
    rep('to DM me anytime.<div class="fb" id="fb_f3b_8"><span class="h"></span></div></div>','to DM me anytime.<div class="fb" id="fb_f3b_8"><span class="h"></span></div></div>'+NEW)
    k=s.find('const KEY='); e=s.find('};',k); K=json.loads(s[k+10:e+1])
    K.update({"f3b_9":["feet"],"f3b_10":["brain"],"f3b_11":["rush"],"f3b_12":["posted"]})
    s=s[:k+10]+json.dumps(K,ensure_ascii=False)+s[e+1:]
    # adverbs: B1+ note
    rep("<i>quite good</i> = OK, not amazing.</p>","<i>quite good</i> = OK, not amazing.</p><p>⬆ <b>B1+:</b> <b>rather</b> = fairly, often a bit negative or formal: <i>The API is rather slow.</i> · With comparatives use <b>much / far / slightly</b>, not <i>very</i>: <i>far more reliable, slightly faster</i> (not <s>very faster</s>).</p>")
    # 4A answer key mentions
    # writing: longer + level up
    rep("<b>Your message in #introductions</b> (50–80 words). Name and role, background, one thing you’re working on, how you feel (an adverb!), an invitation.",
        "<b>Your message in #introductions</b> (70–100 words). Name and role, background, one thing you’re working on, how you feel (an adverb!), an invitation. Use <b>at least two</b> phrases from ⬆ Level up.")
    rep("<b>Your DM to Priya Shah</b> (60–90 words). Why you’re writing, who you are, why you’ll work together, a request for a short call, a polite ending.",
        "<b>Your DM to Priya Shah</b> (80–120 words). Why you’re writing, who you are, why you’ll work together, a request for a short call, a polite ending. Use <b>at least two</b> phrases from ⬆ Level up.")
    rep("words (50–80) · ","words (70–100) · "); rep("(n>=50","(n>=70")
    rep("words (60–90) · ","words (80–120) · "); rep("(n>=60","(n>=80")
    lv='["Level up (B1+)", ["finding my feet", "bear with me", "pick your brain", "no rush", "keep you posted", "jump on a call", "having gone through", "rather than"]]'
    s=s.replace('const P=[["Greeting"','const P=['+lv+',["Greeting"')
    # call phrases
    rep("Thanks for finding the time. · As I said in my message, … · What are the main priorities for Q1? · That sounds really … · Could you tell me more about …? · Shall we …? · It’s been great talking to you.",
        "Thanks for finding the time. · As I said in my message, … · Could you walk me through the main priorities for Q1? · That sounds really … · From my side, I can … · What would success look like for …? · Shall we pencil in a follow-up for …? · I’ll keep you posted. · It’s been great talking to you.")
    # vocab list
    rep('<div class="vg"><h4>From the 1.4 article</h4>','<div class="vg"><h4>⬆ Level up (B1+)</h4><span>I’m still finding my feet</span><span>bear with me</span><span>pick your brain about</span><span>no rush at all</span><span>having gone through …</span><span>rather than</span><span>I’ll keep you posted</span><span>jump on a call</span></div><div class="vg"><h4>From the 1.4 article</h4>')
    # TB timeline label (tb only)
    s=s.replace("3 More formal or informal (3A, table, 3B)","3 More formal or informal (3A, table, ⬆ Level up, 3B a–l)")
    open(P,"w").write(s); print("patched",P)
