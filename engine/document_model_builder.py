from models.document_model import DocumentModel


def build_document_model(pdf_data):

    model = DocumentModel()

    # Header
    model.header = pdf_data.get("header", "")

    # Footer
    model.footer = pdf_data.get("footer", "")

    # Sections
    model.sections = pdf_data.get("sections", [])

    # Tables
    model.tables = pdf_data.get("tables", [])

    # Images
    model.images = pdf_data.get("images", [])

    # Paragraphs
    model.paragraphs = pdf_data.get("paragraphs", [])

    # Full text
    model.text = "\n".join(model.paragraphs)

    # Layout
    model.layout = {
        "page_count": pdf_data.get("page_count", 0),
        "page_wise_content": pdf_data.get("page_wise_content", {})
    }

    # Formatting
    model.formatting = {
        "observations": pdf_data.get("formatting_observations", "")
    }

    return model