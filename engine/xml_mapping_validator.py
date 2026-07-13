from models.validation_result import ValidationResult


def validate_xml_mapping(xml_mapping_rules, xml, pdf):

    results = []

    paragraphs = " ".join(pdf["paragraphs"])

    for rule in xml_mapping_rules:

        field = rule["XML Tag"]
        mandatory = rule["Mandatory"]

        value = xml.get(field, "")

        # Mandatory field missing in XML
        if mandatory.lower() == "yes" and value == "":

            results.append(
                ValidationResult(
                    rule_id=rule["Rule ID"],
                    rule_type="XML_MAPPING",
                    status="FAIL",
                    severity="HIGH",
                    expected=field,
                    actual="",
                    evidence="",
                    message="Mandatory XML field missing.",
                    page=None
                )
            )

            continue

        # XML value found in PDF
        if value != "" and str(value) in paragraphs:

            results.append(
                ValidationResult(
                    rule_id=rule["Rule ID"],
                    rule_type="XML_MAPPING",
                    status="PASS",
                    severity="NONE",
                    expected=field,
                    actual=str(value),
                    evidence=str(value),
                    message="XML value found in generated PDF.",
                    page=None
                )
            )

        # XML value not found in PDF
        else:

            results.append(
                ValidationResult(
                    rule_id=rule["Rule ID"],
                    rule_type="XML_MAPPING",
                    status="FAIL",
                    severity="HIGH",
                    expected=field,
                    actual=str(value),
                    evidence=str(value),
                    message="XML value not found in generated PDF.",
                    page=None
                )
            )

    return results