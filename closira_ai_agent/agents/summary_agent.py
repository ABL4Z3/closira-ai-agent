
from llm import ask_llm

def summarize(history):
    return ask_llm(
    "Summarize into Intent,Details,SOP Gaps,Next Action",
    str(history)
    )
