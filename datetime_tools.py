"""Date and time utilities."""
from datetime import datetime, date, timedelta
import time


def current_datetime():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def date_difference(first, second):
    d1 = datetime.strptime(first, "%Y-%m-%d").date()
    d2 = datetime.strptime(second, "%Y-%m-%d").date()
    return abs((d2 - d1).days)


def format_date(date_text, output_format):
    parsed = datetime.strptime(date_text, "%Y-%m-%d")
    return parsed.strftime(output_format)


def stopwatch():
    input("Press Enter to start the stopwatch...")
    start = time.perf_counter()
    input("Press Enter to stop the stopwatch...")
    elapsed = time.perf_counter() - start
    return elapsed


def countdown_timer(seconds):
    if seconds < 0:
        raise ValueError("Seconds cannot be negative.")
    while seconds:
        mins, secs = divmod(seconds, 60)
        print(f"\rTime remaining: {mins:02d}:{secs:02d}", end="", flush=True)
        time.sleep(1)
        seconds -= 1
    print("\rTime is up!                 ")
