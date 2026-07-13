import re


def parse_docspec(text):

    knowledge = {
        "metadata": {},
        "formatting_rules": [],
        "branding_rules": [],
        "xml_mapping_rules": [],
        "xml_validation_rules": [],
        "conditional_rules": [],
        "layout_rules": [],
        "footer_rules": [],
        "section_mapping": []
    }

    current_table = None

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        if line.startswith("--- TABLE"):
            current_table = line
            continue

        if "|" not in line:
            continue

        columns = [c.strip() for c in line.split("|")]

        # Skip table headers
        if columns[0] == "Rule ID":
            continue

        if columns[0] == "Field":
            continue

        if current_table == "--- TABLE 1 ---":

            if len(columns) >= 2:
                knowledge["metadata"][columns[0]] = columns[1]

        elif current_table == "--- TABLE 2 ---":

            if len(columns) >= 5:

                knowledge["formatting_rules"].append({

                    "rule_id": columns[0],

                    "validation_type": columns[1],

                    "locator": columns[2],

                    "property": columns[3],

                    "expected": columns[4]

                })

        elif current_table == "--- TABLE 3 ---":

            if len(columns) >= 4:

                knowledge["branding_rules"].append({

                    "rule_id": columns[0],

                    "validation_type": columns[1],

                    "locator": columns[2],

                    "expected": columns[3]

                })

        elif current_table == "--- TABLE 4 ---":

            if len(columns) >= 6:

                knowledge["xml_mapping_rules"].append({

                    "rule_id": columns[0],

                    "field_name": columns[1],

                    "xml_tag": columns[2],

                    "mandatory": columns[3],

                    "format": columns[4],

                    "description": columns[5]

                })

        elif current_table == "--- TABLE 5 ---":

            if len(columns) >= 2:

                knowledge["xml_validation_rules"].append({

                    "rule_id": columns[0],

                    "requirement": columns[1]

                })

        elif current_table == "--- TABLE 6 ---":

            if len(columns) >= 3:

                knowledge["conditional_rules"].append({

                    "rule_id": columns[0],

                    "condition": columns[1],

                    "expected_action": columns[2]

                })

        elif current_table == "--- TABLE 7 ---":

            if len(columns) >= 4:

                knowledge["layout_rules"].append({

                    "rule_id": columns[0],

                    "anchor1": columns[1],

                    "anchor2": columns[2],

                    "relation": columns[3]

                })

        elif current_table == "--- TABLE 9 ---":

            if len(columns) >= 2:

                knowledge["footer_rules"].append({

                    "rule_id": columns[0],

                    "text": columns[1]

                })

        elif current_table == "--- TABLE 10 ---":

                if len(columns) >= 3:

                    # Skip table header
                    if columns[0] == "Section ID":
                        continue

                    knowledge["section_mapping"].append({

                        "section_id": columns[0],

                        "section_name": columns[1],

                        "controlled_by": columns[2]

                    })
    return knowledge