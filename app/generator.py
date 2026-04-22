from app.llm import call_ollama


def generate_initial_response(query):
    prompt = f"""
You are a senior software engineer.

Explain clearly using:
- Definition
- Key benefits
- Simple example (no long code)

IMPORTANT:
- Complete all sentences
- Do NOT stop mid-way
- Keep answer concise but complete

Question:
{query}
"""

    return call_ollama(prompt)
