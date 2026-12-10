# Task 4 – Code Explanation: `binary_search.py`

- **Repository:** `TheAlgorithms/Python`
- **Source File:** `searches/binary_search.py`
- **Local Original Copy:** [`Task 4/original_code/binary_search.py`](original_code/binary_search.py)
- **GitHub URL:** https://github.com/TheAlgorithms/Python/blob/master/searches/binary_search.py

---

## Table of Contents

1. [Introduction – What is Binary Search?](#1-introduction--what-is-binary-search)
2. [Purpose – Why is This Algorithm Used?](#2-purpose--why-is-this-algorithm-used)
3. [Code Overview – Important Functions in `binary_search.py`](#3-code-overview--important-functions-in-binary_searchpy)
4. [Line-by-Line Explanation of the Main `binary_search` Function](#4-line-by-line-explanation-of-the-main-binary_search-function)
5. [Variables, Loops, Conditions, and Return Statements](#5-variables-loops-conditions-and-return-statements)
6. [How the Algorithm Works Step by Step](#6-how-the-algorithm-works-step-by-step)
7. [Worked Example (`numbers = [0, 5, 7, 10, 15]`, `target = 10`)](#7-worked-example-numbers--0-5-7-10-15-target--10)
8. [How the Middle Element Is Calculated](#8-how-the-middle-element-is-calculated)
9. [What Happens When the Target Is Found](#9-what-happens-when-the-target-is-found)
10. [What Happens When the Target Is Not Found](#10-what-happens-when-the-target-is-not-found)
11. [Time and Space Complexity (Based on Actual Implementation)](#11-time-and-space-complexity-based-on-the-actual-implementation)

---

## 1. Introduction – What is Binary Search?

**Binary search** is an efficient algorithm used to find the position of a target value inside an already **sorted** list (sorted in ascending order, from smallest to largest).

Instead of checking every element one by one from start to finish (linear search), binary search checks the **middle element** of the current search range:

- If the middle element matches the target, we record its index.
- If the target is smaller than the middle element, the target can only be in the **left half**, so the right half is ignored.
- If the target is larger than the middle element, the target can only be in the **right half**, so the left half is ignored.

By cutting the remaining search space roughly in half on every step, binary search finds items very quickly—even in large lists.

---

## 2. Purpose – Why is This Algorithm Used?

Binary search is used whenever you need fast lookups in sorted data:

- **Speed on large datasets:** Checking 1,000,000 sorted items with linear search can take up to 1,000,000 comparisons, whereas binary search narrows down the range in about 20 comparisons.
- **Finding insertion positions and boundaries:** Helper variants like `bisect_left`, `bisect_right`, `lower_bound`, and `upper_bound` locate where a value belongs in sorted order or find all duplicate occurrences.
- **Building block in real software:** Standard libraries (including Python's built-in `bisect` module), database indexes, and range queries rely on binary search principles.

> **Important Requirement:** The collection **must be sorted in ascending order** first. If the list is unsorted, binary search cannot reliably discard halves. In this file, the search functions explicitly check sorting upfront and raise a `ValueError` if the list is not ascending.

---

## 3. Code Overview – Important Functions in `binary_search.py`

The original `binary_search.py` file (477 lines) contains several related functions and a runnable test/benchmark block:

| Function / Block | Lines | What It Does |
|---|---|---|
| `bisect_left(sorted_collection, item, lo=0, hi=-1)` | 17–62 | Pure-Python version of `bisect.bisect_left`. Returns the first index `i` where all values before `i` are `< item` and values from `i` onward are `>= item`. |
| `bisect_right(sorted_collection, item, lo=0, hi=-1)` | 65–109 | Pure-Python version of `bisect.bisect_right`. Returns the first index `i` where all values before `i` are `<= item` and values from `i` onward are `> item`. |
| `insort_left(sorted_collection, item, lo=0, hi=-1)` | 112–149 | Inserts `item` into `sorted_collection` at the index returned by `bisect_left` (before any equal items). |
| `insort_right(sorted_collection, item, lo=0, hi=-1)` | 152–189 | Inserts `item` into `sorted_collection` at the index returned by `bisect_right` (after any equal items). |
| **`binary_search(sorted_collection, item)`** | **192–242** | **Main iterative binary search function.** Verifies ascending order, searches using `left`/`right` pointers, and returns the **leftmost** matching index (or `-1` if not found). |
| `binary_search_std_lib(sorted_collection, item)` | 245–270 | Performs binary search using Python's built-in `bisect.bisect_left` from the `bisect` standard library module. |
| `binary_search_with_duplicates(sorted_collection, item)` | 273–345 | Uses inner `lower_bound` and `upper_bound` helper functions to return a `list[int]` of **all** indices where `item` occurs (or `[]` if absent). |
| `binary_search_by_recursion(sorted_collection, item, left=0, right=-1)` | 348–400 | Recursive implementation using inner `_binary_search_recursive(left_idx, right_idx)`. Also finds the leftmost occurrence when duplicates exist. |
| `exponential_search(sorted_collection, item)` | 403–439 | Grows a search `bound` by powers of 2 (`1, 2, 4, 8, ...`) until passing `item`, then calls `binary_search_by_recursion` on that smaller slice. |
| `if __name__ == "__main__":` | 450–477 | Runs `doctest.testmod()`, prints sample outputs for `[0, 5, 7, 10, 15]` with `10`, benchmarks the 4 functions in `searches` with `timeit`, and runs an interactive user prompt. |

> **Note on an unclear/subtle detail in the source code:**  
> In `bisect_left` and `bisect_right` (lines 17–109), there is **no** upfront check verifying that `sorted_collection` is sorted, whereas `binary_search`, `binary_search_std_lib`, `binary_search_with_duplicates`, `binary_search_by_recursion`, and `exponential_search` all explicitly validate ascending order and raise `ValueError`. Also, `binary_search` uses `itertools.pairwise` (`lines 14, 224`)—which requires Python 3.10+—while the other search functions check `list(sorted_collection) != sorted(sorted_collection)`.

---

## 4. Line-by-Line Explanation of the Main `binary_search` Function

Below is the exact code from `Task 4/original_code/binary_search.py` (`lines 192–242`, with the docstring omitted for brevity and explained line by line):

```python
def binary_search(sorted_collection: list[int], item: int) -> int:
    if any(a > b for a, b in pairwise(sorted_collection)):
        raise ValueError("sorted_collection must be sorted in ascending order")
    left = 0
    right = len(sorted_collection) - 1
    result = -1

    while left <= right:
        midpoint = left + (right - left) // 2
        current_item = sorted_collection[midpoint]
        if current_item == item:
            result = (
                midpoint  # Found the item, but continue to find leftmost occurrence
            )
            right = midpoint - 1  # Look for more occurrences on the left
        elif item < current_item:
            right = midpoint - 1
        else:
            left = midpoint + 1
    return result
```

### Line-by-Line Breakdown

- **Line 192 (`def binary_search(sorted_collection: list[int], item: int) -> int:`):**  
  Defines the function `binary_search`. It takes `sorted_collection` (expected to be a sorted list of integers) and `item` (the integer to search for), and returns an integer index (`int`).
- **Lines 193–223 (Docstring):**  
  Documents the function, parameters, return behavior (returns `-1` if not found, or the leftmost index if duplicates exist), and `doctest` examples.
- **Lines 224–225 (`if any(a > b for a, b in pairwise(sorted_collection)): raise ValueError(...)`):**  
  Uses `pairwise(sorted_collection)` to inspect every adjacent pair `(a, b)` in the list. If any element `a` is greater than the next element `b`, the list is not sorted in ascending order, so the function stops immediately with a `ValueError`.
- **Line 226 (`left = 0`):**  
  Sets the starting left boundary of the search range to index `0` (the beginning of the list).
- **Line 227 (`right = len(sorted_collection) - 1`):**  
  Sets the starting right boundary to the last valid index of the list. (If the list is empty, `len` is `0`, so `right` becomes `-1`.)
- **Line 228 (`result = -1`):**  
  Initializes `result` to `-1`, which acts as the default "not found" answer unless a match is discovered inside the loop.
- **Line 230 (`while left <= right:`):**  
  Keeps repeating as long as there is at least one element left in the range `[left, right]`. When `left` moves past `right`, the search range is empty and the loop ends.
- **Line 231 (`midpoint = left + (right - left) // 2`):**  
  Calculates the middle index between `left` and `right` using integer division (`//`).
- **Line 232 (`current_item = sorted_collection[midpoint]`):**  
  Reads the value stored at index `midpoint` so it can be compared with `item`.
- **Lines 233–237 (`if current_item == item:`):**  
  Runs when the middle value equals `item`:
  - Saves `result = midpoint` as the best match found so far.
  - Moves `right = midpoint - 1` so the loop keeps checking the left side in case the same value appears earlier in the list.
- **Lines 238–239 (`elif item < current_item:`):**  
  Runs when `item` is smaller than `current_item`. Because the list is sorted, `item` cannot be at `midpoint` or anywhere to its right, so `right` is moved to `midpoint - 1`.
- **Lines 240–241 (`else:`):**  
  Runs when `item > current_item`. `item` cannot be at `midpoint` or anywhere to its left, so `left` is moved to `midpoint + 1`.
- **Line 242 (`return result`):**  
  Returns the leftmost matching index stored in `result`, or `-1` if `item` was never found.

---

## 5. Variables, Loops, Conditions, and Return Statements

### Variables

| Variable | Role |
|---|---|
| `sorted_collection` | Input list (sorted ascending) being searched. |
| `item` | Target value the caller wants to find. |
| `left` | Lower index boundary of the current active search window (starts at `0`). |
| `right` | Upper index boundary of the current active search window (starts at `len(sorted_collection) - 1`). |
| `result` | Stores the found index (starts at `-1`; updated whenever `current_item == item`). |
| `midpoint` | Middle index of the current `[left, right]` range. |
| `current_item` | Element at `sorted_collection[midpoint]` being compared to `item`. |

### Loop

- `while left <= right:` runs repeatedly while the search window `[left, right]` still contains at least one index.
- Every iteration shrinks the window by moving either `left` up (`midpoint + 1`) or `right` down (`midpoint - 1`), guaranteeing the loop eventually terminates.

### Conditions

1. `if any(a > b for a, b in pairwise(sorted_collection)):` — Validation guard before searching; raises `ValueError` on unsorted input.
2. `if current_item == item:` — Match found; records `midpoint` in `result` and narrows `right` to `midpoint - 1` to look for earlier duplicates.
3. `elif item < current_item:` — Target is smaller than middle value; searches the left half (`right = midpoint - 1`).
4. `else:` — Target is larger than middle value; searches the right half (`left = midpoint + 1`).

### Return Statement

- `return result` (line 242) executes after the `while` loop finishes:
  - Returns the **lowest (leftmost) index** where `item` appeared if found one or more times.
  - Returns **`-1`** if `item` was not in `sorted_collection` (including when `sorted_collection` is empty `[]`, where `left = 0` and `right = -1` skips the `while` loop completely).

---

## 6. How the Algorithm Works Step by Step

1. **Validate order:** Check every adjacent pair in `sorted_collection`. If any item is greater than the next item, raise `ValueError`.
2. **Initialize boundaries:** Set `left = 0`, `right = len(sorted_collection) - 1`, and `result = -1`.
3. **Check loop condition:** While `left <= right`, continue; otherwise go to Step 7.
4. **Find middle element:** Compute `midpoint = left + (right - left) // 2` and fetch `current_item = sorted_collection[midpoint]`.
5. **Compare `current_item` and `item`:**
   - If equal: store `result = midpoint` and set `right = midpoint - 1` to check if an earlier copy exists on the left.
   - If `item < current_item`: set `right = midpoint - 1` (discard the middle and right half).
   - If `item > current_item`: set `left = midpoint + 1` (discard the middle and left half).
6. **Repeat:** Go back to Step 3 with the narrowed `[left, right]` window.
7. **Finish:** Return `result` (the leftmost index if found, or `-1` if not found).

---

## 7. Worked Example (`numbers = [0, 5, 7, 10, 15]`, `target = 10`)

Let's trace `binary_search([0, 5, 7, 10, 15], 10)` using the exact lines in `binary_search.py`:

| Index | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| **Value** | `0` | `5` | `7` | `10` | `15` |

### Before the Loop
- `pairwise([0, 5, 7, 10, 15])` checks `(0, 5)`, `(5, 7)`, `(7, 10)`, `(10, 15)` → all ascending, no error raised.
- `left = 0`
- `right = 5 - 1 = 4`
- `result = -1`

### Iteration 1
- Condition: `left <= right` → `0 <= 4` is `True`.
- `midpoint = 0 + (4 - 0) // 2 = 2`
- `current_item = numbers[2] = 7`
- Comparison:
  - `7 == 10` → `False`
  - `10 < 7` → `False`
  - `else:` (`10 > 7`) → `left = midpoint + 1 = 2 + 1 = 3`
- State after Iteration 1: `left = 3`, `right = 4`, `result = -1` (remaining range: `[10, 15]`).

### Iteration 2
- Condition: `left <= right` → `3 <= 4` is `True`.
- `midpoint = 3 + (4 - 3) // 2 = 3 + 1 // 2 = 3 + 0 = 3`
- `current_item = numbers[3] = 10`
- Comparison:
  - `10 == 10` → **`True`!**
  - `result = 3`
  - `right = midpoint - 1 = 3 - 1 = 2`
- State after Iteration 2: `left = 3`, `right = 2`, `result = 3`.

### Loop Exit & Return
- Condition: `left <= right` → `3 <= 2` is `False`. The `while` loop ends.
- `return result` returns **`3`** (and indeed `numbers[3] == 10`).

---

## 8. How the Middle Element Is Calculated

On line 231, the code calculates the middle index using:

```python
midpoint = left + (right - left) // 2
```

### Why it is written this way
- `//` is Python's **floor (integer) division** operator, which always gives a whole-number index (e.g., `1 // 2 == 0`).
- Mathematically, `left + (right - left) // 2` gives the same result as `(left + right) // 2`.
- Writing `left + (right - left) // 2` is a classic programming habit from languages with fixed-size integers (like C or Java) where `left + right` could overflow if both indices are very large. Even though Python integers have arbitrary precision and do not overflow, this formula is still clear and good practice.

---

## 9. What Happens When the Target Is Found

In this specific implementation (`lines 233–237`):

```python
if current_item == item:
    result = (
        midpoint  # Found the item, but continue to find leftmost occurrence
    )
    right = midpoint - 1  # Look for more occurrences on the left
```

1. **It does not `return` immediately.** Instead, it saves `midpoint` into `result`.
2. **It keeps searching to the left** by setting `right = midpoint - 1`.
3. Why? Suppose the list is `[0, 5, 7, 10, 10, 10]` and `item = 10` (doctest at line 215). The first match found might be at index `4` or `5`, but moving `right = midpoint - 1` lets the loop continue until it finds the **leftmost occurrence** (index `3`).
4. Once `left > right`, the `while` loop ends and line 242 returns the last (smallest) `midpoint` saved in `result`.

---

## 10. What Happens When the Target Is Not Found

Suppose we search `numbers = [0, 5, 7, 10, 15]` for `target = 6` (doctest at line 211):

1. `result` starts at `-1`, `left = 0`, `right = 4`.
2. **Iteration 1:** `midpoint = 2`, `current_item = 7`. Since `6 < 7`, `right` becomes `1` (`[0, 5]`).
3. **Iteration 2:** `midpoint = 0`, `current_item = 0`. Since `6 > 0`, `left` becomes `1` (`[5]`).
4. **Iteration 3:** `midpoint = 1`, `current_item = 5`. Since `6 > 5`, `left` becomes `2`.
5. **Loop ends:** Now `left = 2` and `right = 1`, so `left <= right` is `False`.
6. Because `current_item == item` was never `True`, `result` remains `-1`, and line 242 returns **`-1`** to indicate the target is not in the list.

---

## 11. Time and Space Complexity (Based on Actual Implementation)

Looking closely at the **actual code** in `Task 4/original_code/binary_search.py` (not just textbook theory) is important because of the upfront sorting check:

### Main `binary_search(sorted_collection, item)` (`lines 192–242`)

- **Core binary search `while` loop (`lines 230–241`):**
  - **Time complexity:** $O(\log n)$ in the worst and average case (each step halves the remaining `[left, right]` range), and $O(1)$ best case when `sorted_collection` is empty (note: because it continues searching left on a match to find the leftmost duplicate, finding a match at the very first midpoint still continues left for up to $O(\log n)$ steps).
- **Overall function time complexity including the upfront sort check (`lines 224–225`):**
  - Line 224 runs `any(a > b for a, b in pairwise(sorted_collection))`.
  - For a valid sorted list of length $n$, `pairwise` iterates through all $n - 1$ adjacent pairs before the binary search loop starts, so the **actual overall worst/average time complexity of `binary_search()` in this file is $O(n)$**. (On an unsorted list where the very first pair has `a > b`, `any(...)` short-circuits in $O(1)$ and raises `ValueError`.)
- **Space complexity:**
  - **$O(1)$ auxiliary space:** Only fixed scalar variables (`left`, `right`, `result`, `midpoint`, `current_item`) and the lazy `pairwise` iterator are used—no extra list copies are created.

### Complexity Summary of Other Functions in the File

| Function | Time Complexity (Actual Code) | Auxiliary Space Complexity (Actual Code) | Notes from Source |
|---|---|---|---|
| `bisect_left` / `bisect_right` | $O(\log n)$ | $O(1)$ | No upfront sort check; pure binary search loop. |
| `insort_left` / `insort_right` | $O(n)$ | $O(1)$ | `bisect_*` takes $O(\log n)$, then `list.insert()` shifts up to $n$ elements in $O(n)$. |
| `binary_search` | $O(n)$ overall ($O(\log n)$ search loop) | $O(1)$ | `pairwise` validation on line 224 scans $n - 1$ pairs. |
| `binary_search_std_lib` | $O(n)$ overall ($O(\log n)$ search) | $O(n)$ | `list(sorted_collection) != sorted(sorted_collection)` on line 265 allocates sorted copies. |
| `binary_search_with_duplicates` | $O(n)$ overall ($O(\log n)$ bounds) | $O(n)$ | Line 299 allocates sorted copies; returning `list(range(left, right))` can also hold up to $n$ indices. |
| `binary_search_by_recursion` | $O(n)$ overall ($O(\log n)$ recursion) | $O(n)$ (and $O(\log n)$ call stack) | Line 379 allocates sorted copies; recursive calls add $O(\log n)$ stack frames. |
| `exponential_search` | $O(n)$ overall ($O(\log i)$ search phase) | $O(n)$ | Line 427 allocates sorted copies, then calls `binary_search_by_recursion` (which checks sorting again). |
