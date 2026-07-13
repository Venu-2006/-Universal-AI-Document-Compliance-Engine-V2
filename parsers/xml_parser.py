import xml.etree.ElementTree as ET


def parse_xml(xml_path):
    tree = ET.parse(xml_path)
    root = tree.getroot()

    xml_data = {}

    def walk(node):
        if len(node) == 0:
            xml_data[node.tag] = node.text.strip() if node.text else ""
        else:
            for child in node:
                walk(child)

    walk(root)

    return xml_data