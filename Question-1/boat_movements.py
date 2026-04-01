def can_travel_to(game_matrix, from_row, from_column, to_row, to_column):
    rows = len(game_matrix)
    cols = len(game_matrix[0]) if rows else 0

    # Bounds check for both source and destination
    if (from_row < 0 or from_row >= rows or from_column < 0 or from_column >= cols
            or to_row < 0 or to_row >= rows or to_column < 0 or to_column >= cols):
        return False

    dr = to_row - from_row
    dc = to_column - from_column

    # Must be a cardinal move: exactly one of dr/dc is zero, the other non-zero
    if (dr == 0) == (dc == 0):
        return False

    # Step direction for path traversal
    step_r = (1 if dr > 0 else -1) if dr != 0 else 0
    step_c = (1 if dc > 0 else -1) if dc != 0 else 0

    # Check every cell from source (exclusive) to destination (inclusive) is water
    r, c = from_row + step_r, from_column + step_c
    while True:
        if not game_matrix[r][c]:
            return False
        if r == to_row and c == to_column:
            return True
        r += step_r
        c += step_c


if __name__ == "__main__":
    game_matrix = [
        [False, True, True, False, False, False],
        [True, True, True, False, False, False],
        [True, True, True, True, True, True],
        [False, True, True, False, True, True],
        [False, True, True, True, False, True],
        [False, False, False, False, False, False],
    ]

    print(can_travel_to(game_matrix, 3, 2, 2, 2))  # True, Valid move
    print(can_travel_to(game_matrix, 3, 2, 3, 4))  # False, Can't travel through land
    print(can_travel_to(game_matrix, 3, 2, 6, 2))  # False, Out of bounds
