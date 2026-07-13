def build_expected_document(repository, rule_results):

    expected = {
        "expected_sections": [],
        "forbidden_sections": []
    }

    # Create lookup of rule evaluation
    rule_status = {}

    for r in rule_results:
        rule_status[r["rule_id"]] = r["result"]

    # Find section mappings
    sections = repository.get("section_mapping")

    for section in sections:

        rule = section.get("Controlled By")

        name = section.get("Section Name")

        if rule_status.get(rule, False):

            expected["expected_sections"].append(name)

        else:

            expected["forbidden_sections"].append(name)

    return expected