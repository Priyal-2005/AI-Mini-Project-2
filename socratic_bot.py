from retrieval import load_text, retrieve_relevant_section

def socratic_response(context, user_query):
    # Guardrail: refuse direct answer requests
    refusal_triggers = [
        "just give",
        "give me",
        "tell me the answer",
        "just tell",
        "summarize",
        "provide the answer",
        "what is f =",
        "f =",
        "formula now"
    ]

    if any(trigger in user_query.lower() for trigger in refusal_triggers):
        return "I cannot provide the direct answer. Let’s think through it together. What quantities does the text mention as influencing gravitational force?"

    # Additional guard for direct equation attempts
    if "=" in user_query:
        return "Rather than giving the equation directly, can you identify how force depends on mass and distance according to the text?"

    # If asking directly for formula
    if "formula" in user_query.lower():
        return "Instead of stating the formula directly, what relationship does the text describe between mass and gravitational force?"

    # General Socratic guidance
    if context.strip() == "":
        return "I could not find relevant information. Can you rephrase your question?"

    return "Based on the text, what two factors determine the strength of gravitational force?"
    

if __name__ == "__main__":
    text = load_text("data/gravity.txt")

    while True:
        user_input = input("Ask your question (type 'exit' to quit): ")

        if user_input.lower() == "exit":
            break

        retrieved = retrieve_relevant_section(text, user_input)
        response = socratic_response(retrieved, user_input)

        print("\nTutor:", response)