from engine.formatting_validator import validate_formatting
from engine.conditional_validator import validate_conditional_rules
from engine.document_index import build_document_index
from engine.xml_mapping_validator import validate_xml_mapping
def validate(context):

    report = {}
    index = build_document_index(context.pdf)
    report["xml_mapping"] = validate_xml_mapping(
        context.docspec["xml_mapping_rules"],
        context.xml,
        context.pdf
    )
    report["conditional_rules"] = validate_conditional_rules(
        context.docspec["conditional_rules"],
        context.docspec["section_mapping"],
        context.xml,
        context.pdf
    )
    report["formatting"] = validate_formatting(
        context.docspec["formatting_rules"],
        context.pdf["layout"],
        context.xml
    )

    return report