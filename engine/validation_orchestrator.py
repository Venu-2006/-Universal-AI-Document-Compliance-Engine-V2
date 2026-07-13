def split_rule_groups(repository):

    return {

        "Formatting": repository.get("formatting_rules"),

        "Branding": repository.get("branding_rules"),

        "XML Mapping": repository.get("xml_mapping_rules"),

        "Conditional Rules": repository.get("conditional_rules"),

        "Layout": repository.get("layout_rules"),

        "Footer": repository.get("footer_rules"),

        "Sections": repository.get("section_mapping")

    }