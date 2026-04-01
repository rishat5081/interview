# Question 1: Boat Movements

## Problem

A turn-based strategy game has a grid with water (`True`) and land (`False`). The player controls a boat that moves in **cardinal directions only** (N, S, E, W) with **unlimited range**, like a chess rook. The boat travels in a straight line through water and is blocked by land.

Implement `can_travel_to` that returns `True` if the destination is reachable, `False` otherwise.

## Solution

**File:** `boat_movements.py`

### Approach

1. **Bounds check** — reject both source and destination outside the grid
2. **Cardinal validation** — reject diagonal moves and zero-distance moves using `(dr == 0) == (dc == 0)`
3. **Path traversal** — walk cell-by-cell from source to destination; if any cell (including destination) is land, return `False`

### Complexity

- **Time:** O(n) where n = distance between source and destination
- **Space:** O(1) — no extra memory allocated

### Test Cases

```python
print(can_travel_to(game_matrix, 3, 2, 2, 2))  # True  — valid move (1 up)
print(can_travel_to(game_matrix, 3, 2, 3, 4))  # False — land blocks path at (3,3)
print(can_travel_to(game_matrix, 3, 2, 6, 2))  # False — out of bounds
```

### Edge Cases Handled

- Out of bounds source or destination
- Negative source index (Python list wrapping prevented)
- Same position (no movement)
- Diagonal moves (rejected)
- Destination is land
- Path blocked by intermediate land
- Empty matrix

### Bug Fix — Source Bounds Validation

Initial implementation only validated destination bounds. Review identified two bugs:

| Case | Before Fix | After Fix |
|---|---|---|
| `from_row=-1` | `True` (Python silently wraps to last row) | `False` |
| `from_row=10` | `IndexError` crash | `False` |

Fixed by extending the bounds check to validate both source and destination positions.
