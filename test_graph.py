from pipeline import run_pipeline
from app.graph.agent_flow import build_graph

graph = build_graph()

print("\n=== MIGRATION PIPELINE START ===\n")

# ❌ Run broken data (simulate failure)
result = run_pipeline("data/api_v2.json")

if "error" in result:
    print("\n⚠️ Pipeline failed → Sending to AI system\n")

    ai_output = graph.invoke(result)

    print("\n=== AI FIX COMPLETED ===\n")

    # 🔁 Retry with auto-fix
    retry = run_pipeline("data/api_v2.json", auto_fix=True)

    print("\n=== FINAL PIPELINE STATUS ===\n")
    print(retry)
else:
    print("Pipeline success")