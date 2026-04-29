import smtplib
from email.mime.text import MIMEText


SENDER_EMAIL = "rasaputraakanksha2000@gmail.com"
APP_PASSWORD = "nvrpqqujsubiybyr"   # ✅ no spaces


def notify(state):
    print("\n[Notification Agent Running]")

    subject = "🚨 Pipeline Alert - Auto Fix Report"

    body = f"""
Pipeline Failure Detected

ERROR:
{state.get("error")}

DIAGNOSIS:
{state.get("diagnosis", {}).get("summary", "")}

FIX APPLIED:
{state.get("fix", {}).get("fix_summary", "")}

RISK LEVEL:
{state.get("risk_level")}

EXECUTION RESULT:
{state.get("execution_result")}
"""

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = SENDER_EMAIL
    msg["To"] = SENDER_EMAIL

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.sendmail(SENDER_EMAIL, SENDER_EMAIL, msg.as_string())
        server.quit()

        print("✅ Email sent successfully")

    except Exception as e:
        print("❌ Email error:", e)

    return state