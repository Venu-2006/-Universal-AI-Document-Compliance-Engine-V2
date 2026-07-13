def parse_template(template_lines):

    root = []

    stack = [root]

    if_stack = []

    for line in template_lines:

        line = line.strip()

        # ---------------- IF ----------------

        if line.startswith("<IF"):

            condition = (
                line
                .replace("<IF", "")
                .replace(">", "")
                .strip()
            )

            node = {
                "type": "if",
                "condition": condition,
                "true": [],
                "false": []
            }

            stack[-1].append(node)

            if_stack.append(node)

            stack.append(node["true"])

        # ---------------- ELSE ----------------

        elif line == "<ELSE>":

            stack.pop()

            stack.append(if_stack[-1]["false"])

        # ---------------- ENDIF ----------------

        elif line == "</IF>":

            stack.pop()

            if_stack.pop()

        # ---------------- TEXT ----------------

        else:

            stack[-1].append({

                "type": "text",

                "value": line

            })

    return root