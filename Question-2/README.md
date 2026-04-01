# Question 2: Question Versions

## Problem
An application stores question versions as a linked list in a `questions` table. Each row has a `childId` pointing to the next version. The latest version has `childId = NULL`.

Given a question ID, find and return the latest version by following the chain.

### Schema
```sql
TABLE questions
  id       INTEGER NOT NULL PRIMARY KEY
  name     VARCHAR(50) NOT NULL
  childId  INTEGER
  FOREIGN KEY (childId) REFERENCES questions(id)
```

## Solution

**File:** `find_latest_version.sql`

### Approach — Recursive CTE
1. **Base case** — select the row matching the input `questionId`
2. **Recursive step** — join on `q.id = vc.childId` to follow the chain to the next version
3. **Final select** — `WHERE childId IS NULL` returns the end of the chain (latest version)

### Example
```
id=1 (childId=2) → id=2 (childId=3) → id=3 (childId=NULL)

CALL findLatestVersion(1);
-- Returns: id=3, name=..., childId=NULL
```

### Edge Cases Handled
- Input is already the latest version (`childId IS NULL`) — returns itself
- Input doesn't exist — returns no rows
- Long chain — MySQL default recursion limit (1000) prevents infinite loops
