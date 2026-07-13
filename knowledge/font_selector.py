from engine.template_resolver import resolve_placeholders


def select_fonts(formatting_rules, fonts, xml):

    selected = []

    for rule in formatting_rules:

        supported_types = {
            "FONT_SIZE",
            "FONT_COLOR",
            "FONT_FAMILY",
            "FONT_WEIGHT",
            "BOLD",
            "ITALIC",
            "UNDERLINE"
        }

        if rule.get("Validation Type") not in supported_types:
            continue

        locator = resolve_placeholders(
            rule["Locator"],
            xml
        )

        for font in fonts:

            if locator.lower() in font["text"].lower():

                selected.append(font)

                break

    return selected
