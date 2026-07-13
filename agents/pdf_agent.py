from groq import Groq
from config import GROQ_API_KEY, MODEL_NAME

client = Groq(api_key=GROQ_API_KEY)


def analyze_pdf(pdf_text):

    with open("prompts/pdf_prompt.txt", encoding="utf8") as f:
        system_prompt = f.read()

    response = client.chat.completions.create(

        model=MODEL_NAME,

        temperature=0,

        messages=[
            {
                "role": "system",
                "content": system_prompt
            },

            {
                "role": "user",
                "content": pdf_text
            }

        ]

    )

    return response.choices[0].message.content