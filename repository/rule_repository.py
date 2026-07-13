from classifier.table_classifier import classify_table


class RuleRepository:

    def __init__(self):
        self.rules = {}

    def add(self, category, rows):

        if category not in self.rules:
            self.rules[category] = []

        self.rules[category].extend(rows)

    def get(self, category):
        return self.rules.get(category, [])

    def get_all(self):
        return self.rules

    # NEW METHOD
    def get_all_rules(self):

        all_rules = []

        for category, rules in self.rules.items():

            for rule in rules:

                record = rule.copy()

                record["rule_group"] = category

                all_rules.append(record)

        return all_rules


def build_repository(doc):

    repo = RuleRepository()

    for table in doc["tables"]:

        category = classify_table(table)

        if category == "unknown":
            continue

        headers = table[0]

        for row in table[1:]:

            record = {}

            for h, v in zip(headers, row):

                record[h] = v

            repo.add(category, [record])

    return repo