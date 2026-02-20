import os
import openai
from ai.prompt_builder import build_prompt

openai.api_key = os.getenv("OPENAI_API_KEY")

def get_ai_suggestions(rule_results):
    enhanced_results = []

    for issue in rule_results:
        prompt = build_prompt(issue)

        try:
            response = openai.ChatCompletion.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2
            )

            suggestion = response["choices"][0]["message"]["content"]

        except Exception as e:
            suggestion = f"AI suggestion unavailable: {str(e)}"

        issue["ai_suggestion"] = suggestion
        enhanced_results.append(issue)

    return enhanced_results
