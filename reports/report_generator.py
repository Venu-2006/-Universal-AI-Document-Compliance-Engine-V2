def generate_report(validation_results):

    total = 0
    passed = 0
    failed = 0
    not_verified = 0

    for category, results in validation_results.items():

        for result in results:

            total += 1

            status = result.status

            if status == "PASS":
                passed += 1

            elif status == "FAIL":
                failed += 1

            elif status == "NOT VERIFIED":
                not_verified += 1

    if total == 0:
        score = 0
    else:
        score = round((passed / total) * 100, 2)

    report = {

        "overall_score": score,

        "statistics": {

            "total_rules": total,

            "passed": passed,

            "failed": failed,

            "not_verified": not_verified

        },

        "results": validation_results

    }

    return report