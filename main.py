from app.agent import self_reflecting_agent

if __name__ == "__main__":
    query = input("Enter your query: ")

    final_output = self_reflecting_agent(query, iterations=1)

    print("\n[DONE] FINAL OUTPUT:\n", final_output)
