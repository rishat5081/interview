# Question 3: Focus

## Problem
Complete the `FocusableInput` component so that:
- When `focused` prop changes from `false` to `true`, the input receives focus
- If `focused` is `true` on mount, the input receives focus

## Solution

**File:** `FocusableInput.jsx`

### Approach
A single `useEffect` with `[props.focused]` as the dependency array:

```jsx
useEffect(() => {
  if (props.focused && ref.current) {
    ref.current.focus();
  }
}, [props.focused]);
```

### Why This Works
- **Dependency array `[props.focused]`** — effect runs on mount and on every change to `focused`
- **`if (props.focused)`** — only focuses when the prop is truthy (handles `false → true` but not `true → false`)
- **`ref.current` guard** — null-safe check before calling `.focus()`

### Edge Cases Handled
- Mount with `focused={true}` — focuses immediately after render
- `focused` changes `false → true` — triggers focus
- `focused` changes `true → false` — no action (does not blur)
- `ref.current` is null — guard prevents runtime error
