from cerebras.cloud.sdk import Cerebras
import os
from dotenv import load_dotenv

load_dotenv()

client = Cerebras(
    api_key=os.getenv("CEREBRAS_API_KEY")
)

try:
    response = client.chat.completions.create(
        model="llama3.1-8b",
        messages=[{
            "role":"user",
            "content":"tell me the capital of france?"
        }]
    )

    print(response.choices[0].message.content)

except Exception as e:
    print(e)