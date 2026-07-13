from engine.template_resolver import resolve_placeholders


def select_paragraphs(pdf, rules, xml):

    paragraphs = pdf.get("paragraphs", [])

    selected = []

    keywords = set()

    # XML Mapping
    for rule in rules.get("xml_mapping_rules", []):

        tag = rule.get("XML Tag", "")

        if tag in xml:

            keywords.add(str(xml[tag]))

    # Formatting
    for rule in rules.get("formatting_rules", []):

        locator = resolve_placeholders(
            rule.get("Locator", ""),
            xml
        )

        if locator:
            keywords.add(locator)

    # Section Mapping
    for section in rules.get("section_mapping", []):

        name = section.get("Section Name", "")

        if name:
            keywords.add(name)

    for paragraph in paragraphs:

        for keyword in keywords:

            if keyword.lower() in paragraph.lower():

                selected.append(paragraph)

                break

    return list(dict.fromkeys(selected))