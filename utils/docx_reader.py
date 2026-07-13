from docx import Document


def read_docx(path):
    doc = Document(path)

    content = []

    content.append("===== DOCUMENT PARAGRAPHS =====\n")

    # Paragraphs
    for para in doc.paragraphs:
        text = para.text.strip()

        if text:
            content.append(text)

    # Tables
    content.append("\n\n===== DOCUMENT TABLES =====\n")

    for table_no, table in enumerate(doc.tables, start=1):

        content.append(f"\n--- TABLE {table_no} ---")

        for row in table.rows:

            row_data = []

            for cell in row.cells:
                row_data.append(cell.text.strip())

            content.append(" | ".join(row_data))

    # Headers
    content.append("\n\n===== HEADERS =====\n")

    for section in doc.sections:

        header = section.header

        for para in header.paragraphs:

            if para.text.strip():
                content.append(para.text.strip())

    # Footers
    content.append("\n\n===== FOOTERS =====\n")

    for section in doc.sections:

        footer = section.footer

        for para in footer.paragraphs:

            if para.text.strip():
                content.append(para.text.strip())

    return "\n".join(content)