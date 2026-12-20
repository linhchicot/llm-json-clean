#!/usr/bin/env python3
"""Strip <think> blocks and extract valid JSON from LLM output. MIT, Lính Chí Cốt."""
import json,re,sys
def clean(text):
    text=re.sub(r"<think>.*?</think>","",text,flags=re.S|re.I)
    text=re.sub(r"<thinking>.*?</thinking>","",text,flags=re.S|re.I)
    text=re.sub(r"```(?:json)?\s*(.*?)```",r"\1",text,flags=re.S)
    text=text.strip()
    try: return json.loads(text)
    except Exception: pass
    for a,b in [("{","}"),("[","]")]:
        i,j=text.find(a),text.rfind(b)
        if i>=0 and j>i:
            try: return json.loads(text[i:j+1])
            except Exception: continue
    raise ValueError("no valid JSON found")
if __name__=="__main__":
    data=open(sys.argv[1]).read() if len(sys.argv)>1 else sys.stdin.read()
    print(json.dumps(clean(data),ensure_ascii=False,indent=2))
