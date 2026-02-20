def generate_report(results):
    report = "# Spark AI Optimizer Report\n\n"

    for item in results:
        report += f"## Issue: {item['issue']}\n"
        report += f"- File: {item['file']}\n"
        report += f"- Line: {item['line']}\n"
        report += f"- Severity: {item['severity']}\n\n"
        report += f"### AI Suggestion\n{item['ai_suggestion']}\n\n"
        report += "---\n\n"

    return report
