def get_kb(query):
    with open("data/knowledge_base.txt", "r") as f:
        docs = f.readlines()

    for line in docs:
        if any(word in line.lower() for word in query.lower().split()):
            return line.strip()

    return "I'm not sure, but I can escalate this to support."
