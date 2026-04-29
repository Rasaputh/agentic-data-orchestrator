def approve_fix(state):
    print("\n[Approval Agent Running]")
    print("STATE RECEIVED:", state)

    decision = input("\nApprove fix? (yes/no): ")

    approved = decision.lower() == "yes"

    state["approved"] = approved   # 🔥 FORCE INSERT

    print("APPROVED VALUE:", state["approved"])  # 🔥 DEBUG

    return state