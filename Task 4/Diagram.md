# Flowchart of `binary_search()`

This Mermaid flowchart shows the exact control flow of the `binary_search(sorted_collection, item)` function in [`original_code/binary_search.py`](original_code/binary_search.py).

```mermaid
flowchart TD
    A(["Start"]) --> B{"Is sorted_collection sorted in ascending order?"}
    B -- No --> C["Raise ValueError"]
    C --> Z(["End"])
    B -- Yes --> D["Initialize left = 0, right = len(sorted_collection) - 1, result = -1"]
    D --> E{"Is left <= right?"}
    E -- No --> K["Return result (leftmost index or -1)"]
    K --> Z
    E -- Yes --> F["Calculate midpoint = left + (right - left) // 2 and current_item = sorted_collection[midpoint]"]
    F --> G{"Is current_item == item?"}
    G -- Yes --> H["Save result = midpoint and set right = midpoint - 1"]
    H --> E
    G -- No --> I{"Is item < current_item?"}
    I -- Yes --> J["Set right = midpoint - 1"]
    J --> E
    I -- No --> L["Set left = midpoint + 1"]
    L --> E
```

---

## Simple Explanation of the Flow

1. **Start and Sort Check:** When `binary_search()` begins, it first checks whether `sorted_collection` is sorted in ascending order (using `pairwise` in the Python code). If any element is larger than the next one, it raises a `ValueError` and stops immediately.
2. **Initialize Boundaries:** If the list is sorted, it sets `left = 0`, `right = len(sorted_collection) - 1`, and `result = -1` (our default "not found" value).
3. **Loop Condition (`left <= right`):** As long as `left` has not passed `right`, there is still a valid range to check, so the loop continues.
4. **Find the Middle Element:** Inside the loop, the code finds `midpoint` using integer division (`left + (right - left) // 2`) and reads `current_item = sorted_collection[midpoint]`.
5. **Compare `current_item` with `item`:**
   - **If they are equal:** It saves `result = midpoint` and moves `right = midpoint - 1` instead of stopping right away, so it can check whether the same value appears earlier on the left.
   - **If `item` is smaller:** It moves `right = midpoint - 1` to ignore the middle and right side.
   - **Otherwise (`item` is larger):** It moves `left = midpoint + 1` to ignore the middle and left side.
6. **Return and End:** After narrowing down the range until `left > right`, the loop stops and the function returns `result`—giving the leftmost matching index if the target was found, or `-1` if it was not in the list.
