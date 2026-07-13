def compare_models(compliance, document):

    report = {
        "header": {},
        "footer": {},
        "sections": {},
        "missing_sections": [],
        "unexpected_sections": []
    }

    # ----------------------------------
    # HEADER
    # ----------------------------------

    report["header"]["status"] = "Not Implemented"

    # ----------------------------------
    # FOOTER
    # ----------------------------------

    report["footer"]["status"] = "Not Implemented"

    # ----------------------------------
    # Sections
    # ----------------------------------

    expected = []

    for sec in compliance.sections:

        expected.append(sec["Section Name"])

    actual = document.sections

    report["missing_sections"] = [

        s for s in expected

        if s not in actual

    ]

    report["unexpected_sections"] = [

        s for s in actual

        if s not in expected

    ]

    report["sections"]["expected"] = expected

    report["sections"]["actual"] = actual

    return report