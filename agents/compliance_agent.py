import json

from llm.groq_client import client
from knowledge.evidence_selector import select_evidence
from prompts.compliance_prompt import build_prompt
from engine.validation_orchestrator import split_rule_groups


def validate(knowledge):

    print("=" * 60)
    print("Repository Categories")
    print("=" * 60)

    repo = knowledge["rule_repository"]
    rule_groups = split_rule_groups(repo)

    print()
    print("=" * 60)
    print("RULE GROUPS")
    print("=" * 60)

    for group, rules in rule_groups.items():

        print(f"{group:<20} : {len(rules)} rules")

    print("=" * 60)

    print(repo.get_all().keys())

    print("=" * 60)

    evidence = select_evidence(knowledge)

    knowledge["generated_document"] = evidence

    prompt = build_prompt(knowledge)

    print("Prompt Length:", len(prompt))

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        temperature=0,

        response_format={"type": "json_object"},

        messages=[
            {
                "role": "system",
                "content": "You are an Enterprise Compliance Validation Engine."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return json.loads(
        response.choices[0].message.content
    )