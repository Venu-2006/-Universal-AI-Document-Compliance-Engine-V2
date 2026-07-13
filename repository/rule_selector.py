def select_rules(repository, evidence):

    """
    Returns only the rules that are likely
    to be relevant to the uploaded document.
    """

    all_rules = repository.get_all_rules()

    selected = []

    evidence_text = str(evidence).lower()

    for rule in all_rules:

        locator = str(rule.get("Locator", "")).lower()

        if locator and locator in evidence_text:

            selected.append(rule)

        else:

            # Keep rules without explicit locators
            if not locator:

                selected.append(rule)

    return selected