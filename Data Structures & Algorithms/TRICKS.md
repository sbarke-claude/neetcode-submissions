# DSA tricks to remember

Short reminders from problems I solved. Read the matching section before a redo.

## Before coding, on any problem

1. Shrink it: what is the smallest piece I need?
2. Write 4 or 5 answers by hand in a table.
3. Look for the pattern: what stays, what cycles, what only moves forward?
4. Write the rule in one plain sentence, then code it.
5. Test one normal case and one edge case (one element, a tie, already sorted).

## Which pattern? Quick cues

| The problem says | Try |
|---|---|
| Find a partner, or "seen it before?" | Hash map or set |
| Longest or shortest run of neighbours | Sliding window |
| Sorted (or rotated), and O(log n) | Binary search |
| Max or min of every window of size k | Monotonic deque |
| Latest item first, or merge with the one ahead | Stack |
| "Get the min at any time" in O(1) | Second stack |
| Order on a line or by size matters | Sort first |
| List all valid combinations | Backtracking |

## Binary search: getting the inequalities right

Don't reason about `<` and `>` inside the loop. Pick **one yes/no question** first.

1. Choose a question whose answers along the array look like `F F F T T T`.
2. Write the T/F row for a small example. If it comes out `T T T F F F`, flip the question.
3. Drop the question into the template. Only the question changes.

```python
def first_true(nums, question):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if question(mid, hi):
            hi = mid        # mid could be the first T, so keep it
        else:
            lo = mid + 1    # mid is F, so throw it away
    return lo               # lo == hi here
```

If every answer could be F (nothing matches), start with `hi = len(nums)`, or check `nums[lo]` at the end.

**Two loop styles. Don't mix them.**

| Looking for | Loop | Move right | Move left | Return |
|---|---|---|---|---|
| A boundary (first T) | `lo < hi` | `lo = mid + 1` | `hi = mid` | `lo` |
| An exact value | `lo <= hi` | `lo = mid + 1` | `hi = mid - 1` | `mid` when found, else `-1` |

**Example: smallest element of a rotated array.** Compare with the last element.

```
values:                    4  5  6  7  0  1  2
nums[mid] > nums[hi]:      T  T  T  T  F  F  F    flipped, so use the opposite
nums[mid] <= nums[hi]:     F  F  F  F  T  T  T    first T = smallest
```

**Which half has the target?** `target <= nums[-1]` means the right half, otherwise the left half.
The last element is the top of the right half, so it separates the two. The smallest element can't.

Traps I hit:
- `lo = mid` never ends: with `lo = 3, hi = 4`, `mid` is 3 again.
- Returning `mid` instead of `lo`: wrong on `[2,1]`, and `mid` doesn't exist for `[5]`.
- Comparing with the first element: it fails on an array that isn't rotated.
- Forgetting the `while` around the exact-value search.
- Returning the value instead of the index.
- Dry-run length 1, length 2 and no rotation before submitting.

From: [Search in Rotated Sorted Array](find-target-in-rotated-sorted-array/submission-2.py)

## Grid index: `//` and `%`

- Stays, then jumps (`0 0 0 1 1 1`): `//`
- Cycles (`0 1 2 0 1 2`): `%`

```
start row = (box // boxes_per_row) * box_height
start col = (box %  boxes_per_row) * box_width
```

Backwards, from a Sudoku cell to its box: `(r // 3) * 3 + c // 3`

From: [Valid Sudoku](valid-sudoku/submission-0.py)

## Sliding window

- `start` only moves forward.
- An old index before `start` is outside the window, so ignore it.
- Condition: `if ch in last and last[ch] >= start`. The `in` check goes first.
- Test with `"abba"`.

**Window with counts.** The map must always match the window: add 1 when a character enters, subtract 1 when it leaves, once each.

- Longest repeating with `k` changes: valid when `window length - most frequent count <= k`.
- Two loops are still O(n): `l` and `r` each move at most `n` times.

```python
def longest_repeating(s, k):
    count, l, best = {}, 0, 0
    for r in range(len(s)):
        count[s[r]] = count.get(s[r], 0) + 1            # enters once
        while (r - l + 1) - max(count.values()) > k:    # not valid: shrink
            count[s[l]] -= 1                            # leaves once
            l += 1
        best = max(best, r - l + 1)
    return best
```

Traps I hit:
- Starting a new character's count at 0 instead of 1.
- Counting `s[r]` at the top of a single `while` loop: it runs again when only `l` moved. Test with `"ABC"`, `k = 0` (answer 1).
- With a single loop, count `s[r]` right after `r += 1`, and only if `r < n`.

From: [Longest Substring Without Duplicates](longest-substring-without-duplicates/submission-2.py), [Longest Repeating Substring With Replacement](longest-repeating-substring-with-replacement/submission-0.py) (**practise again**)

**Fixed-size window** (Permutation in String). The window is always `len(s1)` long.

- `count` means "how many of each letter I still need".
- Every step, in this order: if too long, the left letter leaves (give it back, `+1`); the new letter enters (`-1`); then check for all zeros.
- Too long means `right - left + 1 > m`, because the length already counts the new letter.

Traps I hit:
- `continue` in a `while` loop skipped `right += 1`, so it never ended.
- `if / else` between entering and leaving: both can happen on one step. Test `"ab"`, `"ab"`.
- Moving `left` without giving the letter back. Test `"ab"`, `"axb"` (False).
- `>=` instead of `>`.

From: [Permutation in String](permutation-string/submission-1.py) (**practise again**)

## Monotonic deque: max of every window

Keep indices whose values go down from front to back. The front is the max (the captain).

For each `i`, in this order:
1. Front too old (`i - dq[0] >= k`): `popleft()`. An `if` is enough, one index expires per step.
2. Weaker ones at the back (`nums[i] >= nums[dq[-1]]`): `pop()` in a `while`. They can never be the max again.
3. `append(i)`.
4. Once `i >= k - 1`, record `nums[dq[0]]`.

```python
from collections import deque

def window_max(nums, k):
    dq, res = deque(), []
    for i in range(len(nums)):
        if dq and i - dq[0] >= k:
            dq.popleft()
        while dq and nums[i] >= nums[dq[-1]]:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            res.append(nums[dq[0]])
    return res
```

Store indices, not values: the index says when it expires. O(n), because each index goes in once and out once.

Traps I hit:
- Clearing the whole deque when only the front had expired.
- Slicing a deque (`del dq[a:b]` doesn't work).
- `dq and` must come first, or `dq[-1]` fails on an empty deque.
- Appending `i` a second time.
- Recording before the first window is full.
- Starting the loop at 1 loses the first window when `k = 1`. Test `[7, 2]`, `k = 1`.

From: [Sliding Window Maximum](sliding-window-maximum/submission-3.py) (**practise again**)

## Sets: have I seen it?

- A duplicate check is: `if x in seen`, fail; else `seen.add(x)`.
- One group, one set. A Sudoku needs a set for each row, column and box.
- One pass is enough: each cell goes into its three sets at once.
- Skip the empty cells (`.`) first.

```python
def valid_sudoku(board):
    rows = [set() for _ in range(9)]
    cols = [set() for _ in range(9)]
    boxes = [set() for _ in range(9)]
    for r in range(9):
        for c in range(9):
            x = board[r][c]
            if x == ".":
                continue
            b = (r // 3) * 3 + c // 3
            if x in rows[r] or x in cols[c] or x in boxes[b]:
                return False
            rows[r].add(x)
            cols[c].add(x)
            boxes[b].add(x)
    return True
```

Watch out: `[set()] * 9` makes nine names for **one** set.

From: [Valid Sudoku](valid-sudoku/submission-0.py)

## Stack

- **Evaluate as you go:** push numbers; on an operator, pop two, and the first one popped is the right-hand side.
- **Compare with the group ahead, not the neighbour:** in Car Fleet, sort by position from the front and keep fleet times on a stack. A car joins if its time is `<=` the top. Ties join.
- Keep times exact. `ceil` merges 2.2 and 2.8 by mistake.

From: [Evaluate Reverse Polish Notation](evaluate-reverse-polish-notation/submission-3.py), [Car Fleet](car-fleet/submission-2.py)

## Design a stack with O(1) minimum

- Don't search for the minimum when asked. Save it at push time.
- Keep a second stack: "the minimum so far" at each level. Push and pop both together.

```
push:       5  7  3  8
stack:      5  7  3  8
minStack:   5  5  3  3
```

- `min(val, minStack[-1] if minStack else val)` handles the first push.

From: [Minimum Stack](minimum-stack/submission-1.py)

## Sort first

- When neighbours on a line affect each other, sort by position, then walk once.
- Keep paired values together: `sorted(zip(position, speed), reverse=True)` puts the car nearest the target first.
- Turn each item into the one number you compare. In Car Fleet: `time = (target - pos) / speed`.
- Cost: O(n log n), because the sort outweighs the single loop.

From: [Car Fleet](car-fleet/submission-2.py) (**needs practice**)

## Backtracking

Draw the tree of choices first. Each node is one call.

1. What does a call need to know? Those are the arguments.
2. When is it finished? That is the base case.
3. When is each choice allowed? One separate `if` per choice, not `if / else`.

```python
def generate(n):
    result, path = [], []

    def backtrack(opened, closed):
        if opened == closed == n:
            result.append("".join(path))
            return
        if closed < opened:
            path.append(")")                # choose
            backtrack(opened, closed + 1)   # explore
            path.pop()                      # undo
        if opened < n:
            path.append("(")
            backtrack(opened + 1, closed)
            path.pop()

    backtrack(0, 0)
    return result
```

From: [Generate Parentheses](generate-parentheses/submission-0.py)

## Hash map: one pass

- Store what you still need, not what you have. For Two Sum: `hm[target - nums[i]] = i`.
- Check `nums[i] in hm` before storing this number's own partner. Otherwise an element can pair with itself.
- A match is found when the second number arrives, so one loop is enough.

- The other way round, often easier to explain: look up `target - x`, then store `hm[x] = i`.

Test with `[3, 3]`, `target = 6` (answer `[0, 1]`).

From: [Two Sum](two-integer-sum/submission-1.py)

## Python traps

- `result.append(path)` saves the same list, which later `pop`s empty. Save `"".join(path)` or `path[:]`.
- `for x in nums: x = int(x)` doesn't change the list. Build a new one.
- `//` rounds down: `-7 // 2` is `-4`. To cut toward zero, use `int(a / b)`; for huge numbers divide the absolute values and add the sign back.
- `"-11".isalnum()` is `False`. Check for operators first and treat the rest as numbers.
- Sort two lists together: `sorted(zip(position, speed), reverse=True)`

## Complexity in one line

- Choices: (choices per slot) ^ (slots) × (cost of each). Brackets: `2^(2n) = 4^n` strings, so O(n · 4^n).
- Balanced brackets are counted by the Catalan numbers, so the tight bound is O(4^n / √n).
- Sorting, then one loop: O(n log n).
- Recursion space is the deepest path, not the number of calls.
