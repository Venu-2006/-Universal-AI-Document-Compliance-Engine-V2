def extract_template(paragraphs):

    template = []

    start = False

    for para in paragraphs:

        text = para.strip()

        if text == "Vehicle Communication Letter":
            start = True

        if not start:
            continue

        # Split paragraphs into logical lines
        lines = text.split("\n")

        for line in lines:

            line = line.strip()

            if line:

                template.append(line)

    return template