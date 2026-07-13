import re

from engine.expression_engine import evaluate


def replace_placeholders(text, xml):

    pattern = r"<(.*?)>"

    matches = re.findall(pattern, text)

    for field in matches:

        value = xml.get(field, "")

        text = text.replace(f"<{field}>", value)

    return text


def render(nodes, xml):

    output = []

    for node in nodes:

        # ----------------------
        # TEXT NODE
        # ----------------------

        if node["type"] == "text":

            output.append(

                replace_placeholders(
                    node["value"],
                    xml
                )

            )

        # ----------------------
        # IF NODE
        # ----------------------

        elif node["type"] == "if":

                if evaluate(node["condition"], xml):

                    output.extend(

                        render(node["true"], xml)

                    )

                else:

                    output.extend(

                        render(node["false"], xml)

                    )

    return output