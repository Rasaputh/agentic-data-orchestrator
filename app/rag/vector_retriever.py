import os


def load_knowledge():
    with open("data/sql_knowledge.txt", "r") as f:
        data = f.read()

    chunks = data.split("SQL Error:")

    cleaned = []
    for chunk in chunks:
        if chunk.strip():
            cleaned.append("SQL Error:" + chunk.strip())

    return cleaned


def retrieve_knowledge(query: str) -> str:
    chunks = load_knowledge()

    query = query.lower()

    # 🔥 simple but reliable matching
    for chunk in chunks:
        if "table not found" in query and "table not found" in chunk.lower():
            return chunk

        if "column not found" in query and "column not found" in chunk.lower():
            return chunk

        if "permission denied" in query and "permission denied" in chunk.lower():
            return chunk

    # fallback
    return chunks[0] if chunks else ""