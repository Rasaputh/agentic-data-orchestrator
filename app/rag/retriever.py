import os


def retrieve_knowledge(query: str) -> str:
    file_path = "data/sql_knowledge.txt"

    if not os.path.exists(file_path):
        return ""

    with open(file_path, "r") as f:
        data = f.read()

    # 🔥 simple keyword matching
    if "table not found" in query.lower():
        return data

    if "column not found" in query.lower():
        return data

    if "permission denied" in query.lower():
        return data

    return ""