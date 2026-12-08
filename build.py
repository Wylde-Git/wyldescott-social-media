import json,re
KEY="https://youtu.be/CLCm-IbQ1zc"; BOOK="https://www.amazon.com/dp/1636805795"
BASE="https://raw.githubusercontent.com/Wylde-Git/wyldescott-social-media/main/videos/"
P={}  # date -> dict(video, title, FB, IG, TT, X (list of thread items))
# ---- Phase 1: SC11 X only
P["2026-12-08"]=dict(time="15:30",video="2026-12-08-rd-sc11-show-me-x.mp4",title="RD SC11 Show me",channels=["X"],
 X=['One hears "That\'ll never work." The other hears "Show me."\n\nRaising Dreamers, Part 1. From a Raising Dreamers talk for parents and educators. Full keynote: '+KEY+'\n\nFollow @WyldeScott for more on raising imaginative kids.',
    "When a child brings you an impossible idea, what's the first thing you usually say?"])
# ---- SC28 (Book day)
sc28_body="Protect the edges of the day."
P["2026-12-09"]=dict(time="07:00",video="2026-12-09-rd-sc28-protect-the-edges.mp4",title="RD SC28 Protect the edges",channels=["FB","IG","TT","X"],
FB="Protect the edges of the day. The hour before bed, and first thing in the morning, is the greatest opportunity — and the biggest risk.\n\nRaising Dreamers, Part 2. A practical moment from a Raising Dreamers talk for parents. The full keynote is on YouTube: "+KEY+"\n\nMore in Raising Dreamers: "+BOOK,
IG="Protect the edges of the day.\n\nThe hour before bed, and first thing in the morning, matters more than we think.\n\nRaising Dreamers, Part 2. From a Raising Dreamers talk for parents and educators. Full keynote: "+KEY+"\n\nMore in Raising Dreamers: "+BOOK,
TT="Protect the edges of the day.\n\nThe hour before bed, and first thing in the morning, is the greatest opportunity — and the biggest risk.\n\nRaising Dreamers, Part 2. From a Raising Dreamers talk. Full keynote: "+KEY+"\n\nMore in Raising Dreamers: "+BOOK,
X=["Protect the edges of the day. The hour before bed, and first thing in the morning, is the greatest opportunity — and the biggest risk.\n\nRaising Dreamers, Part 2. Full keynote: "+KEY+"\n\nMore in Raising Dreamers: "+BOOK])
# ---- SC29 (Follow day)
P["2026-12-11"]=dict(time="07:00",video="2026-12-11-rd-sc29-read-with-them.mp4",title="RD SC29 Read with them",channels=["FB","IG","TT","X"],
FB="Read, read, and more read — with your child.\n\nA nightly story sends them off with imaginative thoughts. And it's free.\n\nRaising Dreamers, Part 3. From a Raising Dreamers talk for parents. The full keynote is on YouTube: "+KEY+"\n\nFollow the page for more on raising imaginative kids.",
IG="Read, read, and more read — with your child. And it's free.\n\nRaising Dreamers, Part 3. From a Raising Dreamers talk for parents and educators. Full keynote: "+KEY+"\n\nFollow for more on raising imaginative kids.",
TT="Read, read, and more read — with your child. And it's free.\n\nRaising Dreamers, Part 3. From a Raising Dreamers talk for parents. Full keynote: "+KEY+"\n\nFollow for more on raising imaginative kids.",
X=["Read, read, and more read — with your child. And it's free.\n\nRaising Dreamers, Part 3. From a Raising Dreamers talk for parents and educators. Full keynote: "+KEY+"\n\nFollow @WyldeScott for more on raising imaginative kids."])
# ---- SC31 (Book day) - derived from 30-day plan Caption 31 (no per-platform variants)
b31="If the brain doesn’t know how to be bored, it will not have the ability to imagine. Try a blank piece of paper. From a Raising Dreamers talk.\n\nRaising Dreamers, Part 4. The full talk is on YouTube: "+KEY+"\n\nMore in Raising Dreamers: "+BOOK
P["2026-12-14"]=dict(time="07:00",video="2026-12-14-rd-sc31-let-them-be-bored.mp4",title="RD SC31 Let them be bored",channels=["FB","IG","TT","X"],FB=b31,IG=b31,TT=b31,
X=["If the brain doesn’t know how to be bored, it will not have the ability to imagine. Try a blank piece of paper.\n\nRaising Dreamers, Part 4. Full keynote: "+KEY+"\n\nMore in Raising Dreamers: "+BOOK])
# ---- SC08 (Follow day)
b8="I think the future is decided on an ordinary Tuesday afternoon. A child walks into a kitchen, or a classroom, with an impossible idea. In that moment the future waits for our response. From a Raising Dreamers talk for parents and educators.\n\nRaising Dreamers, Part 5. The full talk is on YouTube: "+KEY+"\n\n"
P["2026-12-16"]=dict(time="07:00",video="2026-12-16-rd-sc08-ordinary-tuesday.mp4",title="RD SC08 Ordinary Tuesday",channels=["FB","IG","TT","X"],
FB=b8+"Follow the page for more on raising imaginative kids.",IG=b8+"Follow for more on raising imaginative kids.",TT=b8+"Follow for more on raising imaginative kids.",
X=["I think the future is decided on an ordinary Tuesday afternoon. Raising Dreamers, Part 5. Full keynote: "+KEY+" Follow @WyldeScott for more on raising imaginative kids."])
# ---- Podcast (In Conversation No. 1-4)
ptr="The full Raising Dreamers keynote: "+KEY
def pod(date,fn,title,n,fb,ig,tt,x1,xreply,xextra=None):
    d=dict(time="07:00",video=fn,title=title,channels=["FB","IG","TT","X"],FB=fb,IG=ig,TT=tt,X=[x1,xreply]+([xextra] if xextra else []))
    P[date]=d
FU="Follow for more on raising imaginative kids."; FUX="Follow @WyldeScott for more on raising imaginative kids."
# No.1 Brainy Moms (Follow)
u="https://www.youtube.com/watch?v=AcndHpWFSIU"
pod("2026-12-10","2026-12-10-rd-inconversation-brainy-moms.mp4","RD In Conversation No. 1 Brainy Moms",1,
"It's not just that a child can imagine. It's what they do with it.\n\nThe new race in life: creativity and agency. Who has the ability to do something with themselves without being told to?\n\nRaising Dreamers: In Conversation, No. 1. From my conversation with Dr. Amy Moore and Sandy Zamalis on The Brainy Moms Podcast (@TheBrainyMoms). Full episode: "+u+"\n\n"+ptr+"\n\nFollow the page for more on raising imaginative kids.",
"It's not just that a child can imagine. It's what they do with it. The new race in life is creativity plus agency.\n\nRaising Dreamers: In Conversation, No. 1. From my conversation with Dr. Amy Moore and Sandy Zamalis on The Brainy Moms Podcast (@TheBrainyMoms). Full episode: "+u+"\n\n"+ptr+"\n\n"+FU+"\n\n#parenting #imagination #raisingdreamers #kidsandAI",
"It's not just that a child can imagine. It's what they do with it. The new race in life is creativity plus agency.\n\nRaising Dreamers: In Conversation, No. 1. From my conversation with Dr. Amy Moore and Sandy Zamalis on The Brainy Moms Podcast. Full episode: "+u+"\n\n"+ptr+"\n\n"+FU+"\n\n#parenting #imagination #raisingdreamers",
"It's not just that a child can imagine. It's what they do with it: creativity and agency.\n\nRaising Dreamers: In Conversation, No. 1. From my conversation with Dr. Amy Moore and Sandy Zamalis on The Brainy Moms Podcast (@TheBrainyMoms). Full episode: "+u,
ptr+"\n\n"+FUX)
# No.2 LaunchFamily (Follow, CC BY)
u="https://www.youtube.com/watch?v=5pvkxodh52g"
attr='Source: "Raising Human Kids in an AI-Shaped World", LaunchFamily Podcast Ep. 49 (host Jessica Shelley), '+u+', licensed CC BY (Creative Commons Attribution). Edited for length and vertical format.'
pod("2026-12-15","2026-12-15-rd-inconversation-launchfamily.mp4","RD In Conversation No. 2 LaunchFamily",2,
"So what really remains for humans? Creativity, value, and human connection.\n\nThe desire for one another human being to provide value to the community is not going away.\n\nRaising Dreamers: In Conversation, No. 2. From my conversation with Jessica Shelley on LaunchFamily Podcast (@LaunchFamilyAI). Full episode: "+u+"\n\n"+ptr+"\n\nFollow the page for more on raising imaginative kids.\n\n"+attr,
"What remains for humans? Creativity, value, and human connection. Something people simply prefer over AI, computers and robots.\n\nRaising Dreamers: In Conversation, No. 2. From my conversation with Jessica Shelley on LaunchFamily Podcast (@launchfamily). Full episode: "+u+"\n\n"+ptr+"\n\n"+FU+"\n\n#parenting #imagination #raisingdreamers #kidsandAI\n\n"+attr,
"What remains for humans? Creativity, value, and human connection. Something people simply prefer over AI, computers and robots.\n\nRaising Dreamers: In Conversation, No. 2. From my conversation with Jessica Shelley on LaunchFamily Podcast (@launchfamily). Full episode: "+u+"\n\n"+ptr+"\n\n"+FU+"\n\n#parenting #imagination #raisingdreamers\n\n"+attr,
"What remains for humans? Creativity, value, and human connection.\n\nRaising Dreamers: In Conversation, No. 2. From my conversation with Jessica Shelley on LaunchFamily Podcast. Full episode: "+u,
ptr+"\n\n"+FUX, attr)
# No.3 Toddler Years (Book)
u="https://www.youtube.com/watch?v=WdvoqLpIh-o"
pod("2026-12-17","2026-12-17-rd-inconversation-toddler-years.mp4","RD In Conversation No. 3 Toddler Years",3,
"We love Disney and Pixar. We love Santa Claus and the Easter Bunny. We're engrossed in that imaginative, playful world when our children are very small.\n\nThen a few things happen. One, we just stop playing.\n\nRaising Dreamers: In Conversation, No. 3. From my conversation with Cara Tyrrell, M.Ed. on Transforming the Toddler Years (@Core4Parenting). Full episode: "+u+"\n\n"+ptr+"\n\nMore in Raising Dreamers: "+BOOK,
"We love Disney and Pixar. We love Santa Claus and the Easter Bunny. Then a few things happen. One, we just stop playing.\n\nRaising Dreamers: In Conversation, No. 3. From my conversation with Cara Tyrrell, M.Ed. on Transforming the Toddler Years (@core4parenting). Full episode: "+u+"\n\n"+ptr+"\n\nMore in Raising Dreamers: "+BOOK+"\n\n#parenting #imagination #raisingdreamers #kidsandAI",
"We love Disney and Pixar. We love Santa Claus and the Easter Bunny. Then a few things happen. One, we just stop playing.\n\nRaising Dreamers: In Conversation, No. 3. From my conversation with Cara Tyrrell, M.Ed. on Transforming the Toddler Years (@caratalkstoddler). Full episode: "+u+"\n\n"+ptr+"\n\nMore in Raising Dreamers: "+BOOK+"\n\n#parenting #imagination #raisingdreamers",
"We love Disney and Pixar, Santa Claus and the Easter Bunny. Then a few things happen. One, we just stop playing.\n\nRaising Dreamers: In Conversation, No. 3. From my conversation with Cara Tyrrell, M.Ed. on Transforming the Toddler Years. Full episode: "+u,
ptr+"\n\nMore in Raising Dreamers: "+BOOK)
# No.4 Hopelessly Gifted (Follow)
u="https://www.youtube.com/watch?v=OjCLHT3p9Ek"
pod("2026-12-19","2026-12-19-rd-inconversation-hopelessly-gifted.mp4","RD In Conversation No. 4 Hopelessly Gifted",4,
"Put your phone down. Look at your kids, talk to your kids, play with your kids, have fun with your kids.\n\nMy idea: if you haven't built a kid by 12 who's addicted to human connection, you're probably going to lose them to the machine. You want kids addicted to people.\n\nRaising Dreamers: In Conversation, No. 4. From my conversation with Mark Talaga on Hopelessly Gifted Podcast (@hopelesslygifted). Full episode: "+u+"\n\n"+ptr+"\n\nFollow the page for more on raising imaginative kids.",
"My idea: if you haven't built a kid by 12 who's addicted to human connection, you're probably going to lose them to the machine. You want kids addicted to people.\n\nRaising Dreamers: In Conversation, No. 4. From my conversation with Mark Talaga on Hopelessly Gifted Podcast (@hopelesslygifted). Full episode: "+u+"\n\n"+ptr+"\n\n"+FU+"\n\n#parenting #imagination #raisingdreamers #kidsandAI",
"Put your phone down. My idea: if you haven't built a kid by 12 who's addicted to human connection, you're probably going to lose them to the machine. You want kids addicted to people.\n\nRaising Dreamers: In Conversation, No. 4. From my conversation with Mark Talaga on Hopelessly Gifted Podcast. Full episode: "+u+"\n\n"+ptr+"\n\n"+FU+"\n\n#parenting #imagination #raisingdreamers",
"My idea: raise kids addicted to human connection. You want kids addicted to people.\n\nRaising Dreamers: In Conversation, No. 4. From my conversation with Mark Talaga on Hopelessly Gifted Podcast. Full episode: "+u,
ptr+"\n\n"+FUX)
for d,v in P.items():
    v["url"]=BASE+v["video"]
    for i,t in enumerate(v["X"]):
        n=len(re.sub(r'https?://\S+','x'*23,t)); print(d,"X",i,n, "OVER" if n>280 else "")
json.dump(P,open("schedule.json","w"),indent=1,ensure_ascii=False)
