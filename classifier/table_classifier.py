TABLE_PATTERNS = {

    "metadata": [
        "Field",
        "Value"
    ],

    "formatting_rules": [
        "Rule ID",
        "Validation Type",
        "Locator",
        "Property",
        "Expected"
    ],

    "branding_rules": [
        "Rule ID",
        "Validation Type",
        "Locator",
        "Expected"
    ],

    "xml_mapping_rules": [
        "Rule ID",
        "Field Name",
        "XML Tag",
        "Mandatory"
    ],

    "xml_validation_rules": [
        "Rule ID",
        "Requirement"
    ],

    "conditional_rules": [
        "Rule ID",
        "Condition",
        "Expected Action"
    ],

    "layout_rules": [
        "Rule ID",
        "Anchor1",
        "Anchor2",
        "Relation"
    ],

    "footer_rules": [
        "Rule ID",
        "Footer Text"
    ],

    "section_mapping": [
        "Section ID",
        "Section Name",
        "Controlled By"
    ]
}


def classify_table(table):

    if not table:
        return "unknown"

    header = [cell.strip() for cell in table[0]]

    for table_type, pattern in TABLE_PATTERNS.items():

        # Check if every expected column exists
        if all(col in header for col in pattern):
            return table_type

    return "unknown"