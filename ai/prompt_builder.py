def build_prompt(issue):
    return f"""
You are a Spark optimization expert.

Issue detected:
{issue['issue']}

File: {issue['file']}
Line: {issue['line']}

Provide:
1. Why this is a problem
2. Suggested optimization
3. Example improved code snippet
"""
