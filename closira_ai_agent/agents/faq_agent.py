
import json
from llm import ask_llm

with open("data/sop.json") as f:
    SOP=json.load(f)

def faq(query):
    prompt=f'''
Rules:
1. Use ONLY SOP data.
2. If answer absent return ESCALATE.
3. Do not create information.

SOP:{SOP}
'''
    return ask_llm(prompt,query)
