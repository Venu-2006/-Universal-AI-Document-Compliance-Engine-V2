def analyze_rules(rules):

    required = {

        "needs_fonts": False,
        "needs_images": False,
        "needs_layout": False,
        "needs_sections": False,
        "needs_xml": False,
        "needs_header_footer": False

    }

    if rules.get("formatting_rules"):
        required["needs_fonts"] = True

    if rules.get("branding_rules"):
        required["needs_images"] = True

    if rules.get("layout_rules"):
        required["needs_layout"] = True

    if rules.get("section_mapping"):
        required["needs_sections"] = True

    if rules.get("xml_mapping_rules"):
        required["needs_xml"] = True

    if rules.get("metadata"):
        required["needs_header_footer"] = True

    return required 