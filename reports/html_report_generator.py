import os

from datetime import datetime
def generate_html(report):

    with open(
        "templates/report_template.html",
        "r",
        encoding="utf-8"
    ) as f:

        html = f.read()

    recommendations = ""

    for item in report.get("recommendations", []):

        recommendations += f"<li>{item}</li>"

    rows = ""

    for result in report.get("results", []):

        status = result.get("status", "")

        css_class = ""

        if status == "PASS":
                css_class = "pass"

        elif status == "FAIL":
                css_class = "fail"

        else:
                css_class = "notverified"

        severity = result.get("severity", "")

        expected = result.get("expected", "")

        actual = result.get("actual", "")

        evidence = result.get("evidence", "")

        rows += f"""
        <tr>

        <td>{result.get("rule_id","")}</td>

        <td>{result.get("category","")}</td>

        <td class="{css_class}">{status}</td>

        <td>{severity}</td>

        <td>{expected}</td>

        <td>{actual}</td>

        <td>{evidence}</td>

        <td>{result.get("reason","")}</td>

        </tr>
        """
    html = html.replace(
        "{{score}}",
        str(report.get("overall_score", 0))
    )

    html = html.replace(
        "{{status}}",
        report.get("status", "")
    )
    statistics = report.get("statistics", {})
    generated_on = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    html = html.replace(
    "{{generated_on}}",
    generated_on
    )

    html = html.replace(
        "{{docspec_name}}",
        "Document Specification"
    )

    html = html.replace(
        "{{xml_name}}",
        "Input XML"
    )

    html = html.replace(
        "{{pdf_name}}",
        "Generated PDF"
    )
    
    html = html.replace(
        "{{total_rules}}",
        str(statistics.get("total_rules", 0))
    )

    html = html.replace(
        "{{failed}}",
        str(statistics.get("failed", 0))
    )
    html = html.replace(
    "{{passed}}",
    str(statistics.get("passed", 0))
    )

    html = html.replace(
        "{{not_verified}}",
        str(statistics.get("not_verified", 0))
)
    html = html.replace(
        "{{summary}}",
        report.get("summary", "")
    )

    html = html.replace(
        "{{recommendations}}",
        recommendations
    )

    html = html.replace(
        "{{rows}}",
        rows
    )

    os.makedirs("output", exist_ok=True)

    output = "output/compliance_report.html"

    with open(
        output,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(html)

    return output