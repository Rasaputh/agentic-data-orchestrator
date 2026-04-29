def execute_fix(state):
    print("\n[Execution Agent Running]")
    print("STATE RECEIVED BEFORE:", state)

    # 🔥 Always modify state directly
    if not state.get("approved", False):
        state["execution_result"] = "❌ Not approved. Skipping execution."
        print("STATE AFTER:", state)
        return state

    if state.get("safe") != "YES":
        state["execution_result"] = "⚠️ Risk too high. Skipping execution."
        print("STATE AFTER:", state)
        return state

    print("\nExecuting SQL fix...")

    # 🔥 THIS IS THE KEY LINE
    state["execution_result"] = "✅ Fix executed successfully (simulated)"

    print("STATE AFTER:", state)  # 🔥 DEBUG

    return state