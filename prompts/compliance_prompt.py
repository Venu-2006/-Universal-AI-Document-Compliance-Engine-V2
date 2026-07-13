import json
from repository.rule_summarizer import summarize_rules
from knowledge.evidence_builder import build_evidence
from knowledge.spec_compressor import compress_spec
from repository.rule_selector import select_rules

def build_prompt(knowledge):

    spec = knowledge["document_specification"]

    categories = []

    if spec.get("formatting_rules"):
        categories.append("Formatting")

    if spec.get("xml_mapping_rules"):
        categories.append("XML Mapping")

    if spec.get("conditional_rules"):
        categories.append("Conditional Rules")

    if spec.get("layout_rules"):
        categories.append("Layout")

    if spec.get("branding_rules"):
        categories.append("Branding")

    if spec.get("section_mapping"):
        categories.append("Sections")

    evidence = build_evidence(knowledge)

    selected_rules = select_rules(
        knowledge["rule_repository"],
        evidence
    )

    summarized_rules = summarize_rules(
        selected_rules
    )

    payload = {

        "categories": categories,

        "rules": summarized_rules,

        "spec_summary": compress_spec(spec),

        "input_xml": knowledge["input_xml"],

        "evidence": evidence

    }
    schema = """
{
    "overall_score": 95,

    "status": "PASS | PARTIAL PASS | FAIL",

    "executive_summary": "Overall summary of compliance verification.",

    "statistics": {

        "total_rules": 0,

        "passed": 0,

        "failed": 0,

        "not_verified": 0

    },

    "results": [

       {
            "rule_id":"FRM001",

            "category":"Formatting",

            "status":"PASS | FAIL | NOT VERIFIED",

            "severity":"LOW | MEDIUM | HIGH | CRITICAL",

            "expected":"Expected value",

            "actual":"Actual value",

            "evidence":"Evidence from PDF/XML",

            "page":1,

            "recommendation":"How to fix",

            "reason":"Explain why"
        }

    ],

    "recommendations": [

        "Recommendation 1",

        "Recommendation 2"

    ]
}
"""
    print("\n" + "=" * 60)
    print("PROMPT STATISTICS")
    print("=" * 60)

    print("Categories:",
        len(json.dumps(categories)))

    print("Rules:",
        len(json.dumps(payload["rules"])))

    print("Spec Summary:",
        len(json.dumps(payload["spec_summary"])))

    print("XML:",
        len(json.dumps(payload["input_xml"])))

    print("Evidence:",
        len(json.dumps(payload["evidence"])))

    print("=" * 60)
    return f"""
You are an Enterprise AI Document Compliance Verification Engine.

Your job is to verify whether the Generated Document complies with the uploaded Document Specification.

IMPORTANT RULES

1. Validate ONLY the categories listed below.

2. Use ONLY the supplied evidence.

3. Never invent information.

4. Never assume missing information.

5. If evidence is insufficient, return "NOT VERIFIED".

6. Every validation result MUST include:

   - Rule ID
   - Category
   - Status
   - Severity
   - Expected Value
   - Actual Value
   - Evidence
   - Page Number (if available)
   - Recommendation
   - Reason

7. "Expected" must come from the Document Specification.

8. "Actual" must come from the Generated PDF or XML.

9. "Evidence" must quote the relevant extracted evidence used for validation.

10. Recommendations must be specific and actionable.

11. Produce ONLY valid JSON.

12. Do NOT return Markdown.

13. Follow the JSON schema EXACTLY.

14. If a rule cannot be verified, set:
    - status = "NOT VERIFIED"
    - actual = ""
    - evidence = ""
    - page = null
    and explain why in the reason.
Required JSON Schema

{schema}

Evidence

{json.dumps(payload, indent=2)}
"""