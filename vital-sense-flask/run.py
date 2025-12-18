from threading import Thread
from app import app, init_db, run_scheduler

def main():
	# Initialize DB (creates tables)
	init_db()

	# Start scheduler in background thread
	scheduler_thread = Thread(target=run_scheduler, daemon=True)
	scheduler_thread.start()

	print("💓 Starting Vital Sense (development server) on http://127.0.0.1:5000")
	app.run(debug=True, port=5000)

if __name__ == '__main__':
	main()
