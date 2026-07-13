import json
import os

from groq import Groq
from config import GROQ_API_KEY, MODEL_NAME

client = Groq(api_key=GROQ_API_KEY)


def generate_knowledge_base(docspec_text):

    with open(
        "prompts/knowledge_prompt.txt",
        "r",
        encoding="utf-8"
    ) as f:

        system_prompt = f.read()

    response = client.chat.completions.create(

        model=MODEL_NAME,

        temperature=0,

        response_format={"type": "json_object"},   # Force JSON

        messages=[

            {
                "role": "system",
                "content": system_prompt
            },

            {
                "role": "user",
                "content": docspec_text
            }

        ]

    )

    knowledge = json.loads(
        response.choices[0].message.content
    )

    os.makedirs("knowledge", exist_ok=True)

    with open(
        "knowledge/docspec_knowledge.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            knowledge,
            f,
            indent=4,
            ensure_ascii=False
        )

    return knowledge