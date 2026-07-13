def build_knowledge(rules, xml, pdf):

    return {

        "document_specification": {

            "metadata": rules.get("metadata", []),

            "formatting_rules": rules.get("formatting_rules", []),

            "branding_rules": rules.get("branding_rules", []),

            "layout_rules": rules.get("layout_rules", []),

            "conditional_rules": rules.get("conditional_rules", []),

            "xml_mapping_rules": rules.get("xml_mapping_rules", []),

            "section_mapping": rules.get("section_mapping", [])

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