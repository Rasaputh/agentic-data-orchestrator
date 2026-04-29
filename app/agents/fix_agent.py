import subprocess
from app.rag.vector_retriever import retrieve_knowledge


def parse_fix(output: str):
    lines = output.split("\n")

    fix_summary = ""
    steps = []

    for line in lines:
        if line.startswith("FIX:"):
            fix_summary = line.replace("FIX:", "").strip()

        if line.strip().startswith("1.") or line.strip().startswith("2."):
            steps.append(line.strip())

    return {
        "fix_summary": fix_summary,
        "steps": steps
    }


def generate_fix(error_message: str) -> dict:

    knowledge = retrieve_knowledge(error_message)

    prompt = f"""
    You are a senior data engineer.

    STRICTLY use this knowledge:
    {knowledge}

    ERROR:
    {error_message}

    Give output strictly:

    FIX: <short fix>

    STEPS:
    1. Step one
    2. Step two
    """

    command = [
        "snow",
        "cortex",
        "complete",
        prompt,
        "--connection",
        "cortex_key_conn"
    ]

    result = subprocess.run(command, capture_output=True, text=True)

    print("\n[Fix CLI OUTPUT]")
    print("STDOUT:", result.stdout)

    return parse_fix(result.stdout)