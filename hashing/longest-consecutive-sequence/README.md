# Longest Consecutive Sequence (Medium)

## Problem

Given an unsorted array of integers `nums`, return the length of the
longest consecutive elements sequence. The algorithm must run in O(n) time.

**Example 1:**

```
Input: nums = [100,4,200,1,3,2]
Output: 4
Explanation: The longest consecutive sequence is [1, 2, 3, 4].
```

**Example 2:**

```
Input: nums = [0,3,7,2,5,8,4,6,0,1]
Output: 9
```

**Constraints:**
- `0 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`

## Approach

Put every number into a set — this gives O(1) average membership testing
and discards duplicates for free. A number `n` can only be the *start* of a
run if `n - 1` is not in the set; that single check is what keeps this O(n)
instead of O(n²): every number gets an O(1) "am I a start?" check, but only
true run-starts ever trigger a forward walk. From each start, walk forward
(`n+1`, `n+2`, ...) while each next value is present in the set, counting
the run length as you go, and track the maximum across all starts.

The reason the total work stays linear despite the nested-looking walk is
that every number is visited at most twice overall: once for its own "am I
a start?" check, and at most once more as part of the single forward walk
from its run's true start (interior and ending numbers of a run fail the
start check and are never walked *from*, only ever walked *past*).

## Edge Cases

- **Empty array** — no elements to check, loop body never runs, returns 0.
- **All duplicates** (e.g. `[5,5,5]`) — the set collapses to `{5}`, giving
  one run of length 1.
- **Already-sorted consecutive input** — still O(n), because only the true
  start of the run passes the `n - 1 not in num_set` check; every other
  element is skipped as a starting point.
- **Negative numbers and gaps** — `n - 1` / `n + 1` arithmetic works
  identically for negatives; a gap simply ends a run early.

## Complexity

- **Time:** O(n) — building the set is O(n), and although the algorithm has
  a nested loop, every element is examined a constant number of times in
  total across all the walks combined.
- **Space:** O(n) — the set holds up to n distinct values.

[<- Previous](../group-anagrams/README.md) | [Category Index](../README.md) | [Next ->](../subarray-sum-equals-k/README.md)
