# My Explanation of `binary_search()`

**Student:** Gowsickrajan A.  
**Reference File:** [`original_code/binary_search.py`](original_code/binary_search.py) (`TheAlgorithms/Python`)

---

## 1. What is Binary Search?

Binary search is a fast way to look up an item in a list that is already arranged from smallest to largest. Instead of reading every item from the start one by one, you open the list right in the middle and compare that middle number with the number you want. Depending on whether your target is smaller or larger, you throw away half of the list and repeat the same idea on the remaining half.

---

## 2. Why is Binary Search Used?

When a list has only a few items, checking them one after another feels quick. But if a list has thousands or millions of numbers, checking every single one takes too long. Binary search cuts the remaining choices in half on every round, so it reaches the answer in far fewer steps. It is used because it is much faster for searching sorted data.

---

## 3. How Does the Program Work?

When I read the `binary_search(sorted_collection, item)` function in `original_code/binary_search.py`, here is how it works from top to bottom:

1. **First, it checks if the list is sorted:**  
   Before doing any searching, the function uses `pairwise(sorted_collection)` to compare each number with the number right next to it (`a > b`). If any earlier number is bigger than the next one, the list is not in ascending order, so the program stops and raises a `ValueError`.
2. **Next, it sets the starting boundaries:**  
   It sets `left` to index `0`, `right` to the last index (`len(sorted_collection) - 1`), and `result` to `-1`.
3. **Then, it searches in halves using a `while` loop:**  
   In each round, it picks the middle index (`midpoint`), checks the value there (`current_item`), and shrinks the range to either the left half or the right half.
4. **Even after finding a match, it checks left for duplicates:**  
   Instead of stopping right away when it sees a match, it stores that index in `result` and keeps checking the left side (`right = midpoint - 1`) so that if the same number appears multiple times, it returns the **leftmost** (first) index.
5. **Finally, it returns `result`:**  
   When the loop ends, it returns the leftmost matching index, or `-1` if the number was never found.

---

## 4. Explanation of Important Variables

- **`left`:** Marks the left edge (starting index) of the part of the list we are still searching. It begins at `0` and moves right (`midpoint + 1`) whenever the middle value is too small.
- **`right`:** Marks the right edge (ending index) of the part of the list we are still searching. It begins at `len(sorted_collection) - 1` and moves left (`midpoint - 1`) when the middle value is too big—or when a match is found and we want to check for an earlier copy.
- **`midpoint`:** Holds the middle index between `left` and `right`, calculated using `left + (right - left) // 2`. The `//` operator gives a whole number index.
- **`current_item`:** Holds the actual number inside the list at `sorted_collection[midpoint]`, which we compare against `item`.
- **`result`:** Stores the answer to return at the end. It starts at `-1` (meaning "not found yet") and gets updated to `midpoint` whenever `current_item == item`.

---

## 5. Explanation of the `while` Loop

The loop line is:

```python
while left <= right:
```

This loop keeps running as long as `left` has not crossed past `right`. When `left` is smaller than or equal to `right`, there is still at least one element left between them to check. Once `left` becomes greater than `right`, there are no elements left in the search range, so the loop stops and the function moves to `return result`.

---

## 6. Explanation of `if`, `elif`, and `else` Conditions

Inside the `while` loop, the function decides what to do next using three branches:

- **`if current_item == item:`**  
  The middle number matches the target! The code saves `result = midpoint` and sets `right = midpoint - 1` so the loop can still check if the same number appears earlier on the left.
- **`elif item < current_item:`**  
  The target is smaller than the middle number. Because the list is sorted from smallest to largest, the target cannot be at `midpoint` or anywhere to the right of it. So the code moves `right = midpoint - 1` to look only in the left side.
- **`else:`**  
  If the target is not equal to `current_item` and not smaller than `current_item`, then it must be larger (`item > current_item`). The code moves `left = midpoint + 1` to look only in the right side.

---

## 7. Step-by-Step Example

Let's trace the code with:
- `numbers = [0, 5, 7, 10, 15]` (indices `0, 1, 2, 3, 4`)
- `target = 10`

### Start
- Ascending check passes (`0 <= 5 <= 7 <= 10 <= 15`).
- `left = 0`, `right = 4`, `result = -1`.

### Round 1
- `left <= right` (`0 <= 4`) is true.
- `midpoint = 0 + (4 - 0) // 2 = 2`.
- `current_item = numbers[2] = 7`.
- Compare `10` with `7`: `10` is bigger than `7`, so the `else` branch runs and sets `left = 2 + 1 = 3`.
- Now `left = 3`, `right = 4`, `result = -1`.

### Round 2
- `left <= right` (`3 <= 4`) is true.
- `midpoint = 3 + (4 - 3) // 2 = 3`.
- `current_item = numbers[3] = 10`.
- Compare `10` with `10`: `if current_item == item` is true!
- The code saves `result = 3` and sets `right = 3 - 1 = 2` to check if another `10` exists to the left.
- Now `left = 3`, `right = 2`, `result = 3`.

### Stop and Return
- `left <= right` (`3 <= 2`) is false, so the `while` loop ends.
- The function runs `return result`, giving **`3`** (the index of `10` in `[0, 5, 7, 10, 15]`).

---

## 8. What Happens When the Target Is Found?

When `current_item == item`, this implementation does **not** return immediately. Instead:

1. It saves the index in `result = midpoint`.
2. It shrinks the right boundary to `right = midpoint - 1` so it keeps searching the left side for any earlier duplicate of the same value.
3. If an earlier match is found, `result` gets updated to that smaller index; if not, `left` eventually crosses `right`, the loop stops, and `return result` returns the **leftmost occurrence** index.

---

## 9. What Happens When the Target Is Not Found?

If the target number is not in the list (for example, searching for `6` in `[0, 5, 7, 10, 15]`), the `if current_item == item` branch never runs, so `result` stays at its starting value `-1`. Each step still moves `left` up or `right` down until `left` becomes larger than `right`. At that point, the `while` loop ends and the function returns **`-1`**, telling us the target is missing from the list.

---

## 10. What I Learned from This Code

- **Defensive input checking matters:** `binary_search()` does not just assume the caller passed a sorted list—it checks every adjacent pair first using `pairwise()` and raises a `ValueError` if the list is unsorted.
- **Finding the leftmost duplicate takes one extra idea:** Saving `result = midpoint` and continuing with `right = midpoint - 1` is a neat way to guarantee the first matching index when duplicates exist.
- **Integer division and safe midpoint math:** Using `left + (right - left) // 2` always produces a valid whole-number index inside `[left, right]`.
- **Loop termination is easy to follow with clear boundaries:** Because every branch moves either `left` forward or `right` backward, the range shrinks every time and the loop can never get stuck forever.
