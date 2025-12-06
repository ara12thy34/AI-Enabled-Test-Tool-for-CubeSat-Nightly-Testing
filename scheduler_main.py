from apscheduler.schedulers.blocking import BlockingScheduler
from processing import run_nightly_processing

scheduler = BlockingScheduler()

@scheduler.scheduled_job("cron", hour=2, minute=0)
def nightly_job():
    print("Running nightly job...")
    run_nightly_processing()

if __name__ == "__main__":
    print("Scheduler started...")
    scheduler.start()