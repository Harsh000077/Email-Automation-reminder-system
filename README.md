📧 Email Automation \& Reminder System



🚀 Overview



This project is a Python-based system that automates sending reminder emails using CSV data. It personalizes messages, schedules tasks, logs activity, and generates reports.



\---



🎯 Problem



Manual emails for reminders (meetings, payments, tasks) are repetitive and error-prone.

👉 This system automates the process.



\---



✨ Features



\- 📂 Read contacts \& reminders from CSV

\- 🧠 Personalized email templates

\- ⏰ Scheduled execution

\- 🔒 DRY RUN mode (safe testing)

\- 📊 Report generation (CSV)

\- 📝 Logging system



\---



🛠️ Tech Stack



Python, Pandas, smtplib, schedule, datetime, logging, python-dotenv



\---



📁 Structure



data/

templates/

outputs/

logs/

images/

main.py

requirements.txt

README.md



\---



⚙️ Setup



python -m venv venv

venv\\Scripts\\activate

pip install -r requirements.txt



Create ".env":



EMAIL=your\_email@gmail.com

PASSWORD=your\_app\_password



\---



▶️ Run



python main.py



\---



🧪 Output



\[DRY RUN] Email to harsh@gmail.com



Report ("outputs/report.csv")



email,name,status,time

harsh@gmail.com,Harsh,DRY\_RUN,2026-05-05



\---



📸 Screenshots



\- project\_structure.png

\- contacts\_csv.png

\- reminders\_csv.png

\- email\_template.png

\- terminal\_output.png

\- report\_output.png



\---



🎤 Interview Answer



«I built a Python-based email automation system that reads CSV data, personalizes templates, schedules tasks, and generates logs and reports.»



\---



👨‍💻 Author



Harsh Kolte

