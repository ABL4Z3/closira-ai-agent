
def detect(text):
    triggers=["refund","angry","manager","human","complaint"]
    for t in triggers:
        if t in text.lower():
            return True,t
    return False,None
