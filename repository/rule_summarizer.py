def summarize_rules(rules):

    summaries = []

    for rule in rules:

        summary = {}

        # Keep only meaningful fields
        for key in (
            "Rule ID",
            "Validation Type",
            "Locator",
            "Expected",
            "Condition",
            "XML Tag",
            "Section",
            "Brand",
            "Rule"
        ):

            if key in rule and rule[key]:
                summary[key] = rule[key]

        # Preserve rule group
        if "rule_group" in rule:
            summary["rule_group"] = rule["rule_group"]

        summaries.append(summary)

    return summaries