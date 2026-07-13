import re


def select_xml(xml_mapping_rules, xml):

    selected = {}

    for rule in xml_mapping_rules:

        tag = rule.get("XML Tag", "")

        if tag in xml:

            selected[tag] = xml[tag]

    return selected