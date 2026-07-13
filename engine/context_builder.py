from models.compliance_context import ComplianceContext


def build_context(docspec, xml, pdf):

    context = ComplianceContext()

    context.docspec = docspec

    context.xml = xml

    context.pdf = pdf

    return context