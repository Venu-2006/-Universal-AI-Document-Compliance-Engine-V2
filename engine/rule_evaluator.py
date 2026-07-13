from engine.expression_engine import evaluate


def evaluate_rules(normalized_rules, xml):

    results = []

    for rule in normalized_rules:

        # Only evaluate conditional rules
        if rule["type"] != "conditional_rules":
            continue

        condition = rule["attributes"].get("condition")

        if not condition:
            continue

        passed = evaluate(condition, xml)

        results.append({

            "rule_id": rule["id"],

            "condition": condition,

            "expected_action":
                rule["attributes"].get("expected_action"),

            "result": passed

        })

    return results