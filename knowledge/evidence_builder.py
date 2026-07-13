from knowledge.rule_analyzer import analyze_rules
from knowledge.xml_selector import select_xml
from knowledge.font_selector import select_fonts
from knowledge.paragraph_selector import select_paragraphs  
def build_evidence(knowledge):

    rules = knowledge["document_specification"]
    pdf = knowledge["generated_document"]

    required = analyze_rules(rules)

    evidence = {}

    # Header / Footer
    if required["needs_header_footer"]:
        evidence["header"] = pdf.get("header", "")
        evidence["footer"] = pdf.get("footer", "")

    # Fonts
    if required["needs_fonts"]:

        evidence["fonts"] = select_fonts(
            rules.get("formatting_rules", []),
            pdf.get("fonts", []),
            knowledge.get("input_xml", {})
        )

    # Images
    if required["needs_images"]:

        evidence["images"] = pdf.get("images", [])[:20]

    # Layout
    # Layout
    if required["needs_layout"]:

        evidence["blocks"] = pdf.get("blocks", [])[:100]

        evidence["page_count"] = pdf.get("page_count", 0)

    # Sections
    # Sections
    if required["needs_sections"]:

        evidence["sections"] = pdf.get("sections", [])[:50]

    # XML Mapping
    if required["needs_xml"]:

        evidence["xml"] = select_xml(
            rules.get("xml_mapping_rules", []),
            knowledge.get("input_xml", {})
        )

        evidence["paragraphs"] = select_paragraphs(
            pdf,
            rules,
            knowledge.get("input_xml", {})
        )

    return evidence