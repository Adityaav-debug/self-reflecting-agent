from app.llm import call_ollama

REFLECTION_CRITERIA = """
Evaluate the response based on:
1. Clarity
2. Completeness
3. Accuracy
4. Conciseness
5. Relevance

Return:
- Strengths
- Weaknesses
- Specific improvements
"""


def reflect_response(query, draft):
    prompt = f"""
You are a strict AI reviewer.

User Query:
{query}

Draft Response:
{draft}

{REFLECTION_CRITERIA}
"""
    return call_ollama(prompt)
