def build_document_index(pdf):

    index = {}

    # Complete text
    index["text"] = "\n".join(pdf["paragraphs"])

    # Fast lookup
    index["paragraph_set"] = set(
        p.strip().lower()
        for p in pdf["paragraphs"]
        if p.strip()
    )

    # Sections
    index["sections"] = set(
        s.strip().lower()
        for s in pdf["sections"]
    )

    # Layout
    index["layout"] = pdf["layout"]

    return index