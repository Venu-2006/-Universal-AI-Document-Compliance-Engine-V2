import re


def resolve_placeholders(text, xml):

    placeholders = re.findall(r"<(.*?)>", text)

    for p in placeholders:

        if p in xml:

            text = text.replace(f"<{p}>", str(xml[p]))

    return text