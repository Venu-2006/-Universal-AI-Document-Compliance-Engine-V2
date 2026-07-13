def generate_recommendations(results):

    recommendations = []

    for category, rule_results in results.items():

        for result in rule_results:

            # Handle both ValidationResult objects and dictionaries
            status = result.status if hasattr(result, "status") else result.get("status", "")
            rule_id = result.rule_id if hasattr(result, "rule_id") else result.get("rule_id", "")
            message = result.message if hasattr(result, "message") else result.get("message", "")

            if status == "FAIL":

                recommendations.append(
                    f"{rule_id}: {message}"
                )

            elif status == "NOT FOUND":

                recommendations.append(
                    f"{rule_id}: Required content is missing from the generated document."
                )

            elif status == "NOT VERIFIED":

                recommendations.append(
                    f"{rule_id}: Manual verification is recommended."
                )

    if not recommendations:

        recommendations.append(
            "No compliance issues were detected."
        )

    return recommendations