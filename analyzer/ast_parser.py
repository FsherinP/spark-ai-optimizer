import os
import ast

def extract_spark_patterns(repo_path):
    findings = []

    for root, _, files in os.walk(repo_path):
        for file in files:
            if file.endswith(".py"):
                full_path = os.path.join(root, file)
                with open(full_path, "r", encoding="utf-8") as f:
                    source = f.read()

                tree = ast.parse(source)

                for node in ast.walk(tree):
                    if isinstance(node, ast.Call):
                        if hasattr(node.func, "attr"):
                            method_name = node.func.attr
                            findings.append({
                                "file": full_path,
                                "method": method_name,
                                "line": node.lineno
                            })

    return findings
