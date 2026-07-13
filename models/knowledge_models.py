from pydantic import BaseModel
from typing import List, Dict, Optional


class Rule(BaseModel):
    id: str
    description: str


class Condition(BaseModel):
    condition: str
    action: str


class XMLField(BaseModel):
    name: str
    value: str


class Section(BaseModel):
    name: str
    content: List[str]


class DocSpecKnowledge(BaseModel):

    metadata: Dict

    formatting_rules: List[Dict]

    branding_rules: List[Dict]

    xml_mapping: List[Dict]

    xml_validation: List[Dict]

    conditional_rules: List[Dict]

    layout_rules: List[Dict]

    footer_rules: List[Dict]

    template: str


class XMLKnowledge(BaseModel):

    fields: List[XMLField]


class PDFKnowledge(BaseModel):

    header: str

    footer: str

    sections: List[str]

    paragraphs: List[str]

    page_count: int