
from cerebras.cloud.sdk import Cerebras
from dotenv import load_dotenv
import os

load_dotenv(override=True)

client=Cerebras(api_key=os.getenv("CEREBRAS_API_KEY"))

def ask_llm(system_prompt,user_prompt):
    response=client.chat.completions.create(
    model="llama3.1-8b",
    messages=[
    {"role":"system","content":system_prompt},
    {"role":"user","content":user_prompt}
    ],
    temperature=0.2,
    max_tokens=400
    )
    return response.choices[0].message.content
