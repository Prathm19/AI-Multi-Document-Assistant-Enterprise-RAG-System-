# create client
import os
from dotenv import load_dotenv
from groq import Groq

# load_dotenv()
load_dotenv(dotenv_path=".env")

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_answer(context, question):

    prompt = f"""
You are an AI assistant.

Using the provided context, give a clear, detailed explanation.

Explain:
- What it is
- Why it is used
- Key ideas

Context:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_tokens=300,
    )

    return response.choices[0].message.content

#print("API KEY:", os.getenv("GROQ_API_KEY"))
# --------------------------------------------------------------------------------------------------------
