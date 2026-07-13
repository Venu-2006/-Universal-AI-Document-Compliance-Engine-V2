def normalize_repository(repository):

    normalized = []

    data = repository.get_all()

    for category, rules in data.items():

        for rule in rules:

            obj = {
                "id": None,
                "type": category,
                "attributes": {}
            }

            for key, value in rule.items():

                key_lower = key.lower().replace(" ", "_").replace("/", "_")

                if key_lower == "rule_id":
                    obj["id"] = value

                else:
                    obj["attributes"][key_lower] = value

            normalized.append(obj)

    return normalized