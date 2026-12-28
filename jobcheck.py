#!/usr/bin/env python3
import argparse,json,re,sys
RULES=[(35,["registration fee","training fee","advance payment","আগে টাকা","রেজিস্ট্রেশন ফি","জামানত"],"Asks for money before joining"),(25,["no interview","without interview","ইন্টারভিউ ছাড়া","direct joining"],"No interview / direct joining"),(20,["whatsapp only","telegram","শুধু হোয়াটসঅ্যাপ"],"WhatsApp/Telegram-only recruitment"),(20,["nid copy","passport copy","এনআইডি কপি","bank account","ব্যাংক অ্যাকাউন্ট"],"Asks for sensitive documents/bank details early"),(15,["urgent joining","today only","আজই যোগ","limited seat"],"Urgency pressure"),(15,["gmail.com","yahoo.com","hotmail.com"],"Recruiter uses free email domain")]
def analyze(text):
    low=text.lower();score=0;reasons=[]
    for pts,words,reason in RULES:
        if any(w in low for w in words):score+=pts;reasons.append(reason)
    m=re.search(r"(?:salary|বেতন)[^0-9]{0,20}([0-9,]{5,})",low)
    if m and int(m.group(1).replace(",",""))>=150000:score+=15;reasons.append("Unusually high salary claim")
    return {"score":min(100,score),"level":"High risk — likely fake job" if score>=60 else "Suspicious" if score>=30 else "Lower risk","reasons":reasons or ["No common fake-job signals. Verify company website and office address."]}
def main():
    a=argparse.ArgumentParser();a.add_argument("message",nargs="+");x=a.parse_args();print(json.dumps(analyze(" ".join(x.message)),indent=2));return 0
if __name__=="__main__":sys.exit(main())
