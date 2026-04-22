from app.llm import call_ollama


def refine_response(query, draft, reflection):
    prompt = f"""
You are an AI expert improving answers.

IMPORTANT:
- Complete all sentences
- Do NOT stop mid-way
- Keep answer concise but complete

User Query:
{query}

Original Response:
{draft}

Reflection Feedback:
{reflection}

Rewrite the answer with improvements.
Make it clearer, more complete, and structured.
"""
    return call_ollama(prompt)
