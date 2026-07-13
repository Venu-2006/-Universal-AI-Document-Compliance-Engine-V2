from docx import Document


def parse_docx(docx_path):

    doc = Document(docx_path)

    data = {
        "paragraphs": [],
        "tables": []
    }

    # --------------------
    # Paragraphs
    # --------------------

    for para in doc.paragraphs:

        text = para.text.strip()

        if text:

            data["paragraphs"].append(text)

    # --------------------
    # Tables
    # --------------------

    for table in doc.tables:

        table_data = []

        for row in table.rows:

            cells = []

            for cell in row.cells:

                cells.append(cell.text.strip())

            table_data.append(cells)

        data["tables"].append(table_data)

    return data