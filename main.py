import pandas as pd
import smtplib
import schedule
import time
import os
from email.message import EmailMessage
from datetime import datetime
import logging
from dotenv import load_dotenv

# -------------------------------
# LOAD ENV VARIABLES
# -------------------------------
load_dotenv()

EMAIL = os.getenv("EMAIL")
PASSWORD = os.getenv("PASSWORD")

DRY_RUN = True  # Set False to send real emails

# -------------------------------
# CREATE REQUIRED FOLDERS
# -------------------------------
os.makedirs("logs", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

# -------------------------------
# LOGGING SETUP
# -------------------------------
logging.basicConfig(
    filename="logs/email.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# -------------------------------
# LOAD DATA
# -------------------------------
try:
    contacts = pd.read_csv("data/contacts.csv")
    reminders = pd.read_csv("data/reminders.csv")
except Exception as e:
    print("❌ Error loading CSV files:", e)
    exit()

# CLEAN EMAILS (IMPORTANT FIX)
contacts["email"] = contacts["email"].astype(str).str.strip().str.lower()
reminders["email"] = reminders["email"].astype(str).str.strip().str.lower()

# -------------------------------
# LOAD TEMPLATE
# -------------------------------
try:
    with open("templates/email_template.txt", "r", encoding="utf-8") as f:
        template = f.read()
except Exception as e:
    print("❌ Error loading template:", e)
    exit()

# -------------------------------
# EMAIL SENDER
# -------------------------------
def send_email(to_email, subject, body):
    if DRY_RUN:
        print(f"[DRY RUN] Email to {to_email}")
        return "DRY_RUN"

    try:
        msg = EmailMessage()
        msg["Subject"] = subject
        msg["From"] = EMAIL
        msg["To"] = to_email
        msg.set_content(body)

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(EMAIL, PASSWORD)
            smtp.send_message(msg)

        return "SUCCESS"

    except Exception as e:
        print(f"❌ Failed to send email to {to_email}: {e}")
        logging.error(f"Failed to send email to {to_email}: {e}")
        return "FAILED"

# -------------------------------
# PROCESS REMINDERS
# -------------------------------
def process_reminders():
    report = []

    print("\n🔄 Processing reminders...")

    for _, row in reminders.iterrows():
        try:
            email = row["email"]
            subject = row["subject"]

            print(f"📧 Processing: {email}")

            # MATCH CONTACT
            contact = contacts[contacts["email"] == email]

            if contact.empty:
                print(f"⚠️ No contact found for {email}")
                continue

            contact = contact.iloc[0]

            name = contact.get("name", "User")
            company = contact.get("company", "Company")
            role = contact.get("role", "Member")

            # PERSONALIZE
            body = template.format(
                name=name,
                company=company,
                role=role
            )

            # SEND EMAIL
            status = send_email(email, subject, body)

            # ADD TO REPORT
            report.append({
                "email": email,
                "name": name,
                "status": status,
                "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })

            print(f"✅ Added to report: {email}")

            logging.info(f"{email} | {status}")

        except Exception as e:
            print(f"❌ Error processing {email}: {e}")
            logging.error(f"Error processing {email}: {e}")

    # -------------------------------
    # SAVE REPORT (ALWAYS RUNS)
    # -------------------------------
    df = pd.DataFrame(report)

    if df.empty:
        print("⚠️ No data to save in report.csv")
    else:
        df.to_csv("outputs/report.csv", index=False)
        print("✅ Report generated: outputs/report.csv")

# -------------------------------
# JOB
# -------------------------------
def job():
    print("\n🚀 Running scheduled job...")
    process_reminders()

# -------------------------------
# SCHEDULER
# -------------------------------
schedule.every(1).minutes.do(job)

print("✅ System Started...")

# -------------------------------
# MAIN LOOP
# -------------------------------
while True:
    schedule.run_pending()
    time.sleep(1)