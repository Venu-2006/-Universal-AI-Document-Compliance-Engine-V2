import fitz


def parse_pdf_layout(pdf_path):

    doc = fitz.open(pdf_path)

    pages = []

    for page in doc:

        blocks = []

        data = page.get_text("dict")

        for block in data["blocks"]:

            if "lines" not in block:
                continue

            for line in block["lines"]:

                for span in line["spans"]:

                    blocks.append({

                        "text": span["text"],

                        "font": span["font"],

                        "size": span["size"],

                        "flags": span["flags"],

                        "bbox": span["bbox"]

                    })

        pages.append(blocks)

    doc.close()

    return pages