from langgraph.graph import END
from langgraph.graph import StateGraph
from typing import TypedDict

from app.agents.diagnose_agent import diagnose_error
from app.agents.fix_agent import generate_fix
from app.agents.risk_agent import analyze_risk


# ✅ FINAL STATE (flat structure)
class AgentState(TypedDict):
    error: str
    diagnosis: dict
    fix: dict
    safe: str
    risk_level: str
    reason: str
    approved: bool              # 🔥 ADD THIS
    execution_result: str       # 🔥 ADD THIS


# 🔍 Diagnose Node
def diagnose_node(state):
    print("\n[Diagnose Node Running]")
    print("STATE RECEIVED:", state)

    error = state["error"]
    diagnosis = diagnose_error(error)

    return {
        "error": error,
        "diagnosis": diagnosis
    }


# 🔧 Fix Node
def fix_node(state):
    print("\n[Fix Node Running]")
    print("STATE RECEIVED:", state)

    error = state["error"]
    fix_data = generate_fix(error)

    return {
        "error": error,
        "diagnosis": state["diagnosis"],   # keep previous data
        "fix": fix_data
    }


## 🔥 FINAL CLEAN Risk Node (FORCE CLEAN OUTPUT)
def risk_node(state):
    print("\n[Risk Node Running]")
    print("STATE RECEIVED:", state)

    error = state["error"]
    diagnosis = state["diagnosis"]
    fix = state["fix"]

    risk = analyze_risk(error, fix)

    # 🔥 RETURN ONLY CLEAN STRUCTURE (overwrite everything)
    return {
        "error": error,

        # Only summary (no long details)
        "summary": diagnosis.get("summary", ""),

        # Clean fix
        "fix_summary": fix.get("fix_summary", ""),
        "steps": fix.get("steps", []),

        # Risk info
        "safe": risk.get("safe", ""),
        "risk_level": risk.get("level", ""),
        "reason": risk.get("reason", "")
    }


# 🧠 Graph
from app.agents.approval_agent import approve_fix
from app.agents.execute_agent import execute_fix
from app.agents.notify_agent import notify


def build_graph():
    graph = StateGraph(AgentState)

    # Existing nodes
    graph.add_node("diagnose", diagnose_node)
    graph.add_node("fix", fix_node)
    graph.add_node("risk", risk_node)

    # NEW nodes
    graph.add_node("approval", approve_fix)
    graph.add_node("execute", execute_fix)
    graph.add_node("notify", notify)

    # Entry point
    graph.set_entry_point("diagnose")

    # Flow
    graph.add_edge("diagnose", "fix")
    graph.add_edge("fix", "risk")
    graph.add_edge("risk", "approval")
    graph.add_edge("approval", "execute")
    graph.add_edge("execute", "notify")
    graph.add_edge("notify", END)

    return graph.compile()