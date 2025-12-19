# ==============================
# event_generator.py
# ==============================

import random
import time
from config import LETTERS, NOTE_DURATIONS, DURATION_SEC


def generate_events():
    start_time = time.time()
    events = []

    print('==== pitch와 duration 생성 ====')
    while time.time() - start_time < DURATION_SEC:
        letter = random.choice(LETTERS)
        duration = random.choice(NOTE_DURATIONS)

        events.append({
            "letter": letter,
            "duration": duration
        })

        print(letter, f"({duration}s)")
        time.sleep(duration)

    return events
