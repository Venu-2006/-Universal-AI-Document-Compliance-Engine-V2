def evaluate(condition, xml):

    condition = condition.strip()

    # -------------------------
    # EXISTS
    # -------------------------

    if condition.lower().endswith(" exists"):

        field = condition[:-7].strip()

        return (
            field in xml
            and str(xml[field]).strip() != ""
        )

    # -------------------------
    # MISSING
    # -------------------------

    if condition.lower().endswith(" missing"):

        field = condition[:-8].strip()

        return (
            field not in xml
            or str(xml[field]).strip() == ""
        )

    # -------------------------
    # =
    # -------------------------

    if "=" in condition:

        field, value = condition.split("=", 1)

        field = field.strip()

        value = value.strip()

        return (
            field in xml
            and str(xml[field]).upper() == value.upper()
        )

    # -------------------------
    # >
    # -------------------------

    if ">" in condition:

        field, value = condition.split(">", 1)

        field = field.strip()

        value = float(value.strip())

        return (
            field in xml
            and float(xml[field]) > value
        )

    # -------------------------
    # <
    # -------------------------

    if "<" in condition:

        field, value = condition.split("<", 1)

        field = field.strip()

        value = float(value.strip())

        return (
            field in xml
            and float(xml[field]) < value
        )

    return False