def build_knowledge(repository, xml, pdf):

    return {

        # Store the complete repository object
        "rule_repository": repository,

        # Existing structure (kept for backward compatibility)
        "document_specification": {

            "metadata": repository.get("metadata"),

            "formatting_rules": repository.get("formatting_rules"),

            "branding_rules": repository.get("branding_rules"),

            "layout_rules": repository.get("layout_rules"),

            "conditional_rules": repository.get("conditional_rules"),

            "xml_mapping_rules": repository.get("xml_mapping_rules"),

            "section_mapping": repository.get("section_mapping")

        },

        "input_xml": xml,

        "generated_document": {

            "header": pdf["header"],

            "footer": pdf["footer"],

            "sections": pdf["sections"],

            "paragraphs": pdf["paragraphs"],

            "fonts": pdf["fonts"],

            "images": pdf["images"],

            "blocks": pdf.get("blocks", []),

            "page_count": pdf["page_count"]

        }

    }