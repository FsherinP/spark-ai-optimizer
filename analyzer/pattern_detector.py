"""
pattern_detector.py

Detects Spark-specific anti-patterns from extracted AST findings.
"""

SPARK_ACTIONS = {
    "collect": "Triggers full data collection to driver.",
    "count": "Action that triggers full job execution.",
    "show": "Action that materializes data."
}

WIDE_TRANSFORMATIONS = {
    "join": "Potential shuffle operation.",
    "groupBy": "Wide transformation, may cause shuffle.",
    "repartition": "Forces shuffle.",
    "distinct": "Triggers shuffle."
}


def detect_patterns(findings):
    """
    Takes raw AST findings and categorizes Spark anti-patterns.
    """

    detected_issues = []

    for item in findings:
        method = item["method"]

        # 🔴 Dangerous driver actions
        if method in SPARK_ACTIONS:
            detected_issues.append({
                "file": item["file"],
                "line": item["line"],
                "type": "ACTION",
                "method": method,
                "risk": "HIGH",
                "description": SPARK_ACTIONS[method]
            })

        # 🟠 Wide transformations
        elif method in WIDE_TRANSFORMATIONS:
            detected_issues.append({
                "file": item["file"],
                "line": item["line"],
                "type": "TRANSFORMATION",
                "method": method,
                "risk": "MEDIUM",
                "description": WIDE_TRANSFORMATIONS[method]
            })

        # 🟡 Cache usage check
        elif method == "cache":
            detected_issues.append({
                "file": item["file"],
                "line": item["line"],
                "type": "PERFORMANCE",
                "method": method,
                "risk": "LOW",
                "description": "Ensure cache() is followed by reuse."
            })

        # 🟡 Write operations
        elif method in ["write", "save", "parquet", "csv"]:
            detected_issues.append({
                "file": item["file"],
                "line": item["line"],
                "type": "IO",
                "method": method,
                "risk": "MEDIUM",
                "description": "Verify partitioning before write."
            })

    return detected_issues
