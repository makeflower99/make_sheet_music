from event_generator import generate_events
from note_mapper import Note
from staff_renderer import render_staff_ascii

def main():
    events = generate_events()

    notes = []
    for e in events:
        note = Note(
            pitch=e["letter"],
            duration=e["duration"]
        )
        notes.append(note)

    # === 기존 가로 출력 ===
    pitch_line = "".join([n.pitch for n in notes])
    note_line = ", ".join([n.note for n in notes])

    # === 오선보 출력 ===
    render_staff_ascii(notes)

    print(pitch_line)
    print(note_line)

if __name__ == "__main__":
    main()

