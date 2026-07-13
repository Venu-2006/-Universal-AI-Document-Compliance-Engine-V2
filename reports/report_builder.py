from models.compliance_report import ComplianceReport
from reports.executive_summary import generate_summary
from reports.recommendation_generator import generate_recommendations


def build_report(validation_results):

    total = 0
    passed = 0
    failed = 0
    not_verified = 0

    for category, results in validation_results.items():

        for result in results:

            # Handle ValidationResult objects and dictionaries
            status = result.status if hasattr(result, "status") else result.get("status", "")

            total += 1

            if status == "PASS":
                passed += 1

            elif status == "FAIL":
                failed += 1

            elif status in ("NOT VERIFIED", "NOT FOUND"):
                not_verified += 1

    score = round((passed / total) * 100, 2) if total else 0

    if score >= 95:
        overall_status = "PASS"

    elif score >= 80:
        overall_status = "PARTIAL PASS"

    else:
        overall_status = "FAIL"

    report = ComplianceReport(

        overall_score=score,

        status=overall_status,

        executive_summary="",

        recommendations=[],

        results=validation_results,

        statistics={

            "total_rules": total,

            "passed": passed,

            "failed": failed,

            "not_verified": not_verified

        }

    )

    report.executive_summary = generate_summary(report)

    report.recommendations = generate_recommendations(validation_results)

    return report
