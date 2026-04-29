import subprocess
from app.rag.vector_retriever import retrieve_knowledge


def parse_diagnosis(output: str):
    lines = output.split("\n")

    summary = ""
    details = output.strip()

    for i, line in enumerate(lines):
        if "One-line summary" in line:
            parts = line.split(":", 1)
            if len(parts) > 1 and parts[1].strip():
                summary = parts[1].strip()
            else:
                if i + 1 < len(lines):
                    summary = lines[i + 1].strip()
            break

    return {
        "summary": summary,
        "details": details
    }


def diagnose_error(error_message: str) -> dict:

    knowledge = retrieve_knowledge(error_message)

    prompt = f"""
    You are a SQL expert.

    STRICTLY use this knowledge:
    {knowledge}

    ERROR:
    {error_message}

    Give:
    - One-line summary
    - Detailed explanation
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

    print("\n[Diagnose CLI OUTPUT]")
    print("STDOUT:", result.stdout)

    return parse_diagnosis(result.stdout)