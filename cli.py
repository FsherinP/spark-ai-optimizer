import os
import typer
from analyzer.ast_parser import extract_spark_patterns
from analyzer.spark_rule_engine import evaluate_rules
from ai.optimizer_agent import get_ai_suggestions
from report.markdown_generator import generate_report

app = typer.Typer()

@app.command()
def analyze(repo_path: str):
    """
    Analyze a PySpark repository for optimization improvements.
    """

    if not os.path.exists(repo_path):
        typer.echo("Invalid repository path.")
        raise typer.Exit()

    typer.echo("Scanning repository...")
    findings = extract_spark_patterns(repo_path)

    typer.echo("Running rule engine...")
    rule_results = evaluate_rules(findings)

    typer.echo("Generating AI suggestions...")
    ai_results = get_ai_suggestions(rule_results)

    typer.echo("Generating report...")
    report = generate_report(ai_results)

    with open("spark_ai_report.md", "w") as f:
        f.write(report)

    typer.echo("Analysis complete. Report saved as spark_ai_report.md")

if __name__ == "__main__":
    app()
