from app.generator import generate_initial_response
from app.reflector import reflect_response
from app.refiner import refine_response


def self_reflecting_agent(query, iterations=2):
    print("\n[USER] USER QUERY:", query)

    draft = generate_initial_response(query)
    print("\n--- Initial Response ---\n", draft)

    for i in range(iterations):
        print(f"\n[ITERATION] Iteration {i+1}")

        reflection = reflect_response(query, draft)
        print("\n--- Reflection ---\n", reflection)

        improved = refine_response(query, draft, reflection)
        print("\n--- Improved Response ---\n", improved)

        draft = improved

    return draft
