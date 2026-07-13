import fitz


def read_pdf(path):

    doc = fitz.open(path)

    text = []

    for page_no, page in enumerate(doc):

        text.append(f"\n===== PAGE {page_no+1} =====\n")

        text.append(page.get_text())

    return "\n".join(text)