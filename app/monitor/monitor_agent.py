def detect_failure():
    print("\n[Monitor Agent Running]")

    return {
        "pipeline": "supplier_data_pipeline",
        "error": "SQL compilation error: table not found"
    }