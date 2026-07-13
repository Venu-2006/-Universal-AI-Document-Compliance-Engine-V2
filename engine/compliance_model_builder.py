from models.compliance_model import ComplianceModel


def build_compliance_model(repository, xml):

    model = ComplianceModel()

    # -------------------------
    # Metadata
    # -------------------------

    for item in repository.get("metadata"):

        field = item.get("Field")

        value = item.get("Value")

        if field:
            model.metadata[field] = value

    # -------------------------
    # Formatting
    # -------------------------

    model.formatting = repository.get("formatting_rules")

    # -------------------------
    # Branding
    # -------------------------

    model.branding = repository.get("branding_rules")

    # -------------------------
    # Layout
    # -------------------------

    model.layout = repository.get("layout_rules")

    # -------------------------
    # Footer
    # -------------------------

    model.footer = repository.get("footer_rules")

    # -------------------------
    # XML Mapping
    # -------------------------

    model.xml_mapping = repository.get("xml_mapping_rules")

    # -------------------------
    # Conditions
    # -------------------------

    model.conditions = repository.get("conditional_rules")

    # -------------------------
    # Sections
    # -------------------------

    model.sections = repository.get("section_mapping")

    return model