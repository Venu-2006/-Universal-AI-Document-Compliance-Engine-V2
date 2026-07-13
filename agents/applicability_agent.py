import json

from groq import Groq
from config import GROQ_API_KEY, MODEL_NAME

client = Groq(api_key=GROQ_API_KEY)


def applicability_engine(docspec_knowledge, xml_knowledge):

    with open("prompts/applicability_prompt.txt", "r", encoding="utf-8") as f:
        system_prompt = f.read()

    user_prompt = f"""
DOCSPEC KNOWLEDGE

{json.dumps(docspec_knowledge, indent=2)}

=====================================

XML KNOWLEDGE

{json.dumps(xml_knowledge, indent=2)}
"""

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
                "content": user_prompt
            }
        ]
    )

    return response.choices[0].message.content