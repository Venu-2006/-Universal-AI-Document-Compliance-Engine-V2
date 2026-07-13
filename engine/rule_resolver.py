def build_rule_lookup(docspec):

    lookup = {}

    for section in docspec["section_mapping"]:

        lookup[section["Controlled By"]] = section["Section Name"]

    return lookup