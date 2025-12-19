# ==============================
# note_mapper.py
# ==============================

from config import DURATION_TO_SYMBOL, DURATION_TO_REST_SYMBOL


class Note:
    def __init__(self, pitch, duration):
        self.pitch = pitch
        # Z는 쉼표(rest)로 처리
        if pitch == "Z":
            self.note = DURATION_TO_REST_SYMBOL.get(duration)
        else:
            self.note = DURATION_TO_SYMBOL.get(duration)


        if self.note is None:
            raise ValueError(f"[ERROR] 매핑되지 않은 duration: {duration}")

    def __repr__(self):
        return f"Note(pitch='{self.pitch}', note='{self.note}')"
