def generate_summary(report):

    total = report.statistics.get("total_rules", 0)
    passed = report.statistics.get("passed", 0)
    failed = report.statistics.get("failed", 0)
    not_verified = report.statistics.get("not_verified", 0)

    score = report.overall_score

    if score >= 95:
        status = "Highly Compliant"

    elif score >= 80:
        status = "Mostly Compliant"

    elif score >= 60:
        status = "Partially Compliant"

    else:
        status = "Low Compliance"

    summary = f"""
Overall Compliance Score : {score}%

Overall Status           : {status}

Rules Evaluated          : {total}

Passed                   : {passed}

Failed                   : {failed}

Not Verified             : {not_verified}
"""

    return summary.strip()