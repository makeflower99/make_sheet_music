# ==============================
# config.py
# ==============================

LETTERS = list("ABCDEFGZ")

NOTE_DURATIONS = [
    2.0, 1.0, 0.5, 0.25, 0.125,
    0.0625, 0.03125,
    3.0, 1.5, 0.75, 0.375, 0.1875
]

DURATION_SEC = 16  # 전체 실행 시간(초)

# 음표 매핑
DURATION_TO_SYMBOL = {
    2.0: "𝅝",      # whole note
    1.0: "𝅗𝅥",      # half note
    0.5: "𝅘𝅥",      # quarter note
    0.25: "𝅘𝅥𝅮",     # eighth note
    0.125: "𝅘𝅥𝅯",    # sixteenth note
    0.0625: "𝅘𝅥𝅰",   # thirty-second note
    0.03125: "𝅘𝅥𝅱",  # sixty-fourth note
    3.0: "𝅝.",     # dotted whole
    1.5: "𝅗𝅥.",     # dotted half
    0.75: "𝅘𝅥.",    # dotted quarter
    0.375: "𝅘𝅥𝅮.",   # dotted eighth
    0.1875: "𝅘𝅥𝅯.",  # dotted sixteenth
}

# 쉼표 매핑
DURATION_TO_REST_SYMBOL = {
    2.0: "𝄻",      # whole rest
    1.0: "𝄼",      # half rest
    0.5: "𝄽",      # quarter rest
    0.25: "𝄾",     # eighth rest
    0.125: "𝄿",    # sixteenth rest
    0.0625: "𝅀",   # thirty-second rest
    0.03125: "𝅁",  # sixty-fourth rest
    3.0: "𝄻.",     # dotted whole rest
    1.5: "𝄼.",     # dotted half rest
    0.75: "𝄽.",    # dotted quarter rest
    0.375: "𝄾.",   # dotted eighth rest
    0.1875: "𝄿.",  # dotted sixteenth rest
}
