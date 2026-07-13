def select_evidence(knowledge):

    pdf = knowledge["generated_document"]

    evidence = {

        "header": pdf["header"],

        "footer": pdf["footer"],

        "sections": pdf["sections"],

        "fonts": pdf["fonts"],

        # Limit paragraphs to avoid huge prompts
        "paragraphs": pdf["paragraphs"][:150]

    }

    return evidence