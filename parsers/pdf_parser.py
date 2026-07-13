import fitz  # PyMuPDF


def parse_pdf(pdf_path):

    doc = fitz.open(pdf_path)

    data = {
        "header": "",
        "footer": "",
        "paragraphs": [],
        "sections": [],
        "tables": [],
        "images": [],
        "fonts": [],
        "blocks": [],
        "lines": [],
        "page_count": len(doc),
        "page_wise_content": {}
    }

    for page_no, page in enumerate(doc):

        text = page.get_text()
        blocks = page.get_text("dict")["blocks"]

        data["page_wise_content"][page_no + 1] = text

        if page_no == 0:
            data["header"] = "\n".join(text.split("\n")[:6])

        if page_no == len(doc) - 1:
            data["footer"] = "\n".join(text.split("\n")[-5:])

        for line in text.split("\n"):

            line = line.strip()

            if not line:
                continue

            data["sections"].append({

                "text": line,

                "page": page_no + 1

            })

            # Detect section headings
            if (
                line.isupper()
                and len(line) > 3
                and len(line) < 60
            ):
                data["sections"].append(line)
        for block in blocks:

            if "lines" not in block:
                continue

            for line in block["lines"]:

                for span in line["spans"]:

                    font_info = {

                        "text": span["text"].strip(),

                        "font": span["font"],

                        "size": round(span["size"], 2),

                        "flags": span.get("flags", 0),

                        "color": span.get("color", 0),

                        "page": page_no + 1,

                        "bbox": span["bbox"]

                    }
                    if font_info["text"]:
                        data["fonts"].append(font_info)
        for block in blocks:

            if "bbox" not in block:
                continue

            block_text = ""

            if "lines" in block:

                for line in block["lines"]:

                    for span in line["spans"]:

                        block_text += span["text"] + " "

            block_text = block_text.strip()

            if block_text:

                data["blocks"].append({

                    "page": page_no + 1,

                    "text": block_text,

                    "bbox": block["bbox"]

                })
        image_list = page.get_images(full=True)

        for image in image_list:

            data["images"].append({
                "page": page_no + 1,
                "xref": image[0],
                "width": image[2],
                "height": image[3],
                "colorspace": image[5]
            })
    doc.close()

    return data