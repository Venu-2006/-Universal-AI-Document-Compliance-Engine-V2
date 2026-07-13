from engine.template_resolver import resolve_placeholders
from models.validation_result import ValidationResult


def validate_formatting(formatting_rules, pdf_layout, xml):

    results = []

    # Flatten all pages
    spans = []

    for page in pdf_layout:
        spans.extend(page)

    for rule in formatting_rules:

        # Only validate FONT_SIZE rules
        if rule["Validation Type"] != "FONT_SIZE":
            continue

        locator = resolve_placeholders(
            rule["Locator"],
            xml
        )

        expected = float(rule["Expected"])

        found = False

        for span in spans:

            if locator.lower() in span["text"].lower():

                found = True

                actual = float(span["size"])

                if abs(actual - expected) < 0.1:

                    results.append(
                        ValidationResult(
                            rule_id=rule["Rule ID"],
                            category="Formatting",
                            status="PASS",
                            severity="NONE",
                            expected=str(expected),
                            actual=str(actual),
                            evidence=locator,
                            message="Font size validated"
                        )
                    )

                else:

                    results.append(
                        ValidationResult(
                            rule_id=rule["Rule ID"],
                            category="Formatting",
                            status="FAIL",
                            severity="HIGH",
                            expected=str(expected),
                            actual=str(actual),
                            evidence=locator,
                            message="Font size mismatch"
                        )
                    )

                break

        if not found:

            results.append(
                ValidationResult(
                    rule_id=rule["Rule ID"],
                    category="Formatting",
                    status="NOT FOUND",
                    severity="HIGH",
                    expected=str(expected),
                    actual="",
                    evidence=locator,
                    message="Text not found in PDF"
                )
            )

    return results