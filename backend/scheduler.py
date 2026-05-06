from apscheduler.schedulers.background import BackgroundScheduler
from database import SessionLocal
from models import Lead
from datetime import datetime

scheduler = BackgroundScheduler()

def send_followup_reminders():
    db = SessionLocal()
    try:
        leads = db.query(Lead).all()
        for lead in leads:
            print(f"[{datetime.now().strftime('%H:%M:%S')}] Follow-up reminder sent to {lead.name} at {lead.phone} — interested in: {lead.course_interest}")
    finally:
        db.close()

def start_scheduler():
    scheduler.add_job(send_followup_reminders, "interval", minutes=1)
    scheduler.start()
    print("Scheduler started — follow-up reminders running every 1 minute.")