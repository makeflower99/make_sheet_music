# ==============================
# staff_renderer.py
# ==============================

"""
오선보 ASCII 렌더러
- 옥타브 정보 없이 A~G 음을
- 낮은음자리표(F clef) 기준으로 시각화
"""

def render_staff_ascii(notes):
    # ------------------------------
    # 레이아웃 설정
    # ------------------------------
    rows = 9
    cols_per_note = 3  # 유니코드 음표 폭 고려
    width = max(1, len(notes) * cols_per_note)

    grid = [[" " for _ in range(width)] for _ in range(rows)]

    # ------------------------------
    # 오선(5줄) 그리기
    # ------------------------------
    staff_line_rows = [0, 2, 4, 6, 8]
    for r in staff_line_rows:
        for c in range(width):
            grid[r][c] = "-"

    # ------------------------------
    # 낮은음자리표(F clef) 기준 음 위치
    # ------------------------------
    pitch_to_row = {
        "G": 8,  # 아래줄
        "A": 7,
        "B": 6,
        "C": 5,
        "D": 4,
        "E": 3,
        "F": 2,  # 위쪽
    }

    # ------------------------------
    # 음표 배치
    # ------------------------------
    for i, n in enumerate(notes):
        x = i * cols_per_note

        if n.pitch == "Z":
            r = 4  # 쉼표는 가운데
            grid[r][x] = n.note
        else:
            r = pitch_to_row.get(n.pitch, 4)
            grid[r][x] = n.note

    # ------------------------------
    # 출력
    # ------------------------------
    print("\n[STAFF]")
    for r in range(rows):
        print("".join(grid[r]))
