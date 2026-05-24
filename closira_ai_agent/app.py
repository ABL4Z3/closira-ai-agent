
from agents.faq_agent import faq
from agents.escalation_agent import detect
from agents.summary_agent import summarize

history=[]

while True:
    user=input("Customer: ")
    if user=="exit":
        break

    esc,reason=detect(user)

    if esc:
        print("AI: Escalating to human:",reason)
        break

    response=faq(user)
    print("AI:",response)

    history.append(
    {"customer":user,"ai":response}
    )

print("\nConversation Summary")
print(summarize(history))
