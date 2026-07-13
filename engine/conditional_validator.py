from models.validation_result import ValidationResult
from engine.rule_resolver import build_rule_lookup


def evaluate_condition(condition, xml):

    condition = condition.strip()

    if " exists" in condition.lower():

        field = condition.split()[0]

        return xml.get(field, "") != ""

    if "=" in condition:

        field, value = condition.split("=")

        field = field.strip()

        value = value.strip()

        return str(xml.get(field, "")).upper() == value.upper()

    if ">" in condition:

        field, value = condition.split(">")

        field = field.strip()

        value = float(value.strip())

        return float(xml.get(field, 0)) > value

    return False


def validate_conditional_rules(
    conditional_rules,
    section_mapping,
    xml,
    pdf
):

    results = []

    lookup = build_rule_lookup({
        "section_mapping": section_mapping
    })

    pdf_text = " ".join(pdf["paragraphs"]).lower()

    for rule in conditional_rules:

        condition = rule["Condition"]

        expected = lookup.get(
            rule["Rule ID"],
            rule["Expected Action"]
        )

        satisfied = evaluate_condition(condition, xml)

        if not satisfied:
            continue

        found = expected.lower() in pdf_text

        if found:

            results.append(
                ValidationResult(
                    rule_id=rule["Rule ID"],
                    rule_type="CONDITIONAL",
                    status="PASS",
                    severity="NONE",
                    expected=expected,
                    actual=expected,
                    evidence=expected,
                    message="Conditional rule satisfied.",
                    page=None
                )
            )

        else:

            results.append(
                ValidationResult(
                    rule_id=rule["Rule ID"],
                    rule_type="CONDITIONAL",
                    status="FAIL",
                    severity="HIGH",
                    expected=expected,
                    actual="Section Missing",
                    evidence=condition,
                    message="Expected section not found in PDF.",
                    page=None
                )
            )

    return results