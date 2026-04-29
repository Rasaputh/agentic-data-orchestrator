import pandas as pd
import json
import snowflake.connector
from snowflake_config import SNOWFLAKE_CONFIG


# 🔥 Load Data to Snowflake
def load_to_snowflake(df):
    print("\n[Loading to Snowflake]")

    conn = snowflake.connector.connect(**SNOWFLAKE_CONFIG)
    cursor = conn.cursor()

    try:
        # Clear existing data
        cursor.execute("DELETE FROM employees")

        # Insert new data
        for _, row in df.iterrows():
            cursor.execute(
                "INSERT INTO employees (id, name) VALUES (%s, %s)",
                (int(row["id"]), str(row["name"]))
            )

        conn.commit()
        print("✅ Data loaded into REAL Snowflake table")

    except Exception as e:
        print("❌ Snowflake Error:", e)

    finally:
        cursor.close()
        conn.close()


# 🔁 Main Pipeline
def run_pipeline(file, auto_fix=False):
    print("\n[Running Migration Pipeline]")

    # Load API data
    with open(file) as f:
        data = json.load(f)

    df = pd.DataFrame(data)

    print("Incoming columns:", list(df.columns))

    expected_columns = ["id", "name"]

    # ❌ FAILURE CASE
    if not all(col in df.columns for col in expected_columns):
        print("⚠️ Schema mismatch detected")

        if auto_fix:
            print("🔧 Applying auto-fix...")

            # 🔥 Fix mapping
            df = df.rename(columns={
                "user_id": "id",
                "full_name": "name"
            })

            print("Columns after fix:", list(df.columns))

            # ✅ After fix → load to Snowflake
            if all(col in df.columns for col in expected_columns):
                load_to_snowflake(df)
                print("✅ Data fixed and loaded into Snowflake")
                return {"success": True}

        # ❌ Still failure → send to AI system
        return {
            "error": f"""
PIPELINE FAILURE

Pipeline: supplier_api_ingestion
Stage: Load to Snowflake

Expected columns: {expected_columns}
Received columns: {list(df.columns)}
"""
        }

    # ✅ SUCCESS CASE (no failure)
    load_to_snowflake(df)
    print("✅ Data loaded into Snowflake")
    return {"success": True}