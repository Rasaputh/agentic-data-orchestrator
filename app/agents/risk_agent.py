import subprocess


# 🔍 Parse Cortex output into structured format
def parse_risk_output(output: str):
    lines = output.split("\n")

    safe = ""
    level = ""
    reason = ""

    for line in lines:
        if "SAFE:" in line:
            safe = line.split("SAFE:")[-1].strip()
        elif "RISK:" in line:
            level = line.split("RISK:")[-1].strip()
        elif "REASON:" in line:
            reason = line.split("REASON:")[-1].strip()

    return {
        "safe": safe,
        "level": level,
        "reason": reason
    }


# 🧠 Main Risk Analyzer
def analyze_risk(error_message: str, fix: str) -> dict:

    prompt = f"""
    You are a senior data platform engineer.

    Analyze this error and fix:

    ERROR:
    {error_message}

    FIX:
    {fix}

    Decide:
    1. Is this SAFE to auto-fix? (YES or NO)
    2. Risk level: LOW / MEDIUM / HIGH
    3. Short reasoning

    Answer strictly like:
    SAFE: YES
    RISK: LOW
    REASON: ...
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

    print("\n[Risk CLI OUTPUT]")
    print("STDOUT:", result.stdout)
    print("STDERR:", result.stderr)

    # 🔥 Convert raw text → structured JSON
    structured_output = parse_risk_output(result.stdout)

    return structured_output