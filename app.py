import json

from parsers.docx_parser import parse_docx
from parsers.xml_parser import parse_xml
from parsers.pdf_parser import parse_pdf
from history.history_manager import save_validation
from repository.rule_repository import build_repository
from knowledge.knowledge_builder import build_knowledge

from agents.compliance_agent import validate

from reports.html_report_generator import generate_html


print("Reading DocSpec...")

docspec = parse_docx("input/docspec.docx")

repository = build_repository(docspec)


print("Reading XML...")

xml = parse_xml("input/input.xml")


print("Reading Generated Document...")

pdf = parse_pdf("input/generated.pdf")


print("Building Knowledge...")

knowledge = build_knowledge(
    repository,
    xml,
    pdf
)


print("Calling Groq...")

report = validate(knowledge)

print(json.dumps(report, indent=4))

history_file = save_validation(report)

html_file = generate_html(report)
print("=" * 60)
print("HTML Report Generated")
print(html_file)
print()

print("Validation History Saved")
print(history_file)

print("=" * 60)