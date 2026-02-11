import os

def load_text(file_path):
    with open(file_path, "r") as f:
        return f.read()

def retrieve_relevant_section(text, query):
    sentences = text.split("\n")

    relevant = []
    for line in sentences:
        if any(word.lower() in line.lower() for word in query.split()):
            relevant.append(line)

    return "\n".join(relevant)


if __name__ == "__main__":
    text = load_text("data/gravity.txt")
    query = "What is the formula for gravity?"
    result = retrieve_relevant_section(text, query)
    print(result)