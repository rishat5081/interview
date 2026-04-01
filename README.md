# 🎯 Interview Coding Challenge

A collection of 3 coding challenges covering **algorithms**, **SQL**, and **React** — solved with clean, bug-free, production-quality code.

---

## 📂 Project Structure

```
📦 interview/
├── 📄 README.md
├── 📁 Question-1/          🐍 Python — Algorithms
│   ├── boat_movements.py
│   └── README.md
├── 📁 Question-2/          🗄️ MySQL — Stored Procedures
│   ├── find_latest_version.sql
│   └── README.md
└── 📁 Question-3/          ⚛️ React — Hooks & Refs
    ├── FocusableInput.jsx
    └── README.md
```

---

## 🚢 Question 1: Boat Movements

> **Language:** Python 3.14 &nbsp; | &nbsp; **Topic:** Grid Traversal, Path Validation

A turn-based strategy game with a water/land grid. The boat moves in **cardinal directions** (N, S, E, W) like a chess rook — unlimited range, blocked by land.

### ✅ Solution Highlights

- Validates **both** source and destination bounds
- Cardinal-only check via XOR: `(dr == 0) == (dc == 0)`
- Cell-by-cell path walk — returns `False` on any land cell
- ⏱️ **O(n)** time, **O(1)** space

### 💡 Key Code

```python
def can_travel_to(game_matrix, from_row, from_column, to_row, to_column):
    rows = len(game_matrix)
    cols = len(game_matrix[0]) if rows else 0

    if (from_row < 0 or from_row >= rows or from_column < 0 or from_column >= cols
            or to_row < 0 or to_row >= rows or to_column < 0 or to_column >= cols):
        return False

    dr = to_row - from_row
    dc = to_column - from_column

    if (dr == 0) == (dc == 0):
        return False

    step_r = (1 if dr > 0 else -1) if dr != 0 else 0
    step_c = (1 if dc > 0 else -1) if dc != 0 else 0

    r, c = from_row + step_r, from_column + step_c
    while True:
        if not game_matrix[r][c]:
            return False
        if r == to_row and c == to_column:
            return True
        r += step_r
        c += step_c
```

### 🧪 Test Results

```
can_travel_to(matrix, 3, 2, 2, 2)  → True   ✅ Valid move (1 up)
can_travel_to(matrix, 3, 2, 3, 4)  → False  ✅ Land blocks at (3,3)
can_travel_to(matrix, 3, 2, 6, 2)  → False  ✅ Out of bounds
can_travel_to(matrix, -1, 2, 2, 2) → False  ✅ Invalid source (bug fix)
can_travel_to(matrix, 10, 2, 2, 2) → False  ✅ Invalid source (bug fix)
```

### 🐛 Bug Fix

Initial version only validated destination bounds. Review caught two issues:
| Scenario | Before | After |
|---|---|---|
| Negative source (`-1`) | `True` 🔴 (Python list wrapping) | `False` ✅ |
| Source beyond grid (`10`) | `IndexError` 💥 | `False` ✅ |

---

## 🗄️ Question 2: Question Versions

> **Language:** MySQL 8.4 &nbsp; | &nbsp; **Topic:** Recursive CTE, Linked List Traversal

A `questions` table stores version chains via `childId` foreign keys. Each question points to its next version; the latest version has `childId = NULL`. Given any version ID, find the latest.

### ✅ Solution Highlights

- **Recursive CTE** — traverses the linked list in a single elegant query
- Base case starts at the input ID, recursion follows `childId`
- Final `WHERE childId IS NULL` returns the chain's end

### 💡 Key Code

```sql
WITH RECURSIVE version_chain AS (
    SELECT id, name, childId
    FROM questions
    WHERE id = questionId

    UNION ALL

    SELECT q.id, q.name, q.childId
    FROM questions q
    INNER JOIN version_chain vc ON q.id = vc.childId
)
SELECT id, name, childId
FROM version_chain
WHERE childId IS NULL;
```

### 🧪 Example

```
id=1 (childId→2) → id=2 (childId→3) → id=3 (childId→NULL)

CALL findLatestVersion(1);
-- Returns: id=3 ✅
```

### 🛡️ Edge Cases

- ✅ Input is already the latest version → returns itself
- ✅ Input doesn't exist → returns empty result set
- ✅ Long chains → MySQL recursion limit (1000) prevents infinite loops

---

## ⚛️ Question 3: Focus

> **Language:** React v19 &nbsp; | &nbsp; **Topic:** `useEffect`, `useRef`, `forwardRef`

Complete the `FocusableInput` component so the input receives focus when the `focused` prop is `true` on mount or transitions from `false` → `true`.

### ✅ Solution Highlights

- Single `useEffect` with `[props.focused]` dependency
- Null-safe `ref.current` guard before calling `.focus()`
- 3 lines of code — minimal and correct

### 💡 Key Code

```jsx
const FocusableInput = (props) => {
  const ref = useRef(null);

  useEffect(() => {
    if (props.focused && ref.current) {
      ref.current.focus();
    }
  }, [props.focused]);

  return <TextInput ref={ref} />;
};
```

### 🧪 Behavior

| Scenario | Result |
|---|---|
| Mount with `focused={true}` | 🎯 Input receives focus |
| `focused` changes `false → true` | 🎯 Input receives focus |
| `focused` changes `true → false` | ⏸️ No action (does not blur) |
| `ref.current` is null | 🛡️ Guard prevents runtime error |

---

## 🛠️ Tech Stack

| Question | Language | Key Concepts |
|---|---|---|
| 🚢 Q1 | Python 3.14 | Grid traversal, bounds checking, path validation |
| 🗄️ Q2 | MySQL 8.4 | Recursive CTE, linked list, stored procedures |
| ⚛️ Q3 | React v19 | `useEffect`, `useRef`, `forwardRef`, DOM focus |

---

## 🚀 How to Run

### Question 1 — Python
```bash
cd Question-1
python3 boat_movements.py
```

### Question 2 — MySQL
```sql
SOURCE Question-2/find_latest_version.sql;
CALL findLatestVersion(1);
```

### Question 3 — React
```bash
cd Question-3
# Include FocusableInput.jsx in a React project with react-dom v19
```

---

## 📝 License

This repository contains solutions to interview coding challenges for educational purposes.
