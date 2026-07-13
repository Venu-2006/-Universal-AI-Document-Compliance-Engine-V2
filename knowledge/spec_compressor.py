def compress_spec(spec):

    return {

        "formatting_rules": len(spec.get("formatting_rules", [])),

        "xml_mapping_rules": len(spec.get("xml_mapping_rules", [])),

        "conditional_rules": len(spec.get("conditional_rules", [])),

        "layout_rules": len(spec.get("layout_rules", [])),

        "branding_rules": len(spec.get("branding_rules", [])),

        "section_mapping": len(spec.get("section_mapping", []))

    }