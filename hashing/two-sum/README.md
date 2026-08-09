# Two Sum (Easy)

## Problem

Given an array of integers `nums` and an integer `target`, return the
indices of the two numbers that add up to `target`. Assume exactly one
solution exists, and the same element may not be used twice.

**Example 1:**

```
Input: nums = [2,7,11,15], target = 9
Output: [0,1]
Explanation: nums[0] + nums[1] == 9, so return [0, 1].
```

**Example 2:**

```
Input: nums = [3,2,4], target = 6
Output: [1,2]
```

**Constraints:**
- `2 <= nums.length <= 10^4`
- `-10^9 <= nums[i] <= 10^9`
- `-10^9 <= target <= 10^9`
- Exactly one valid answer exists.

## Approach

Walk the array once, keeping a dict that maps each value seen so far to its
index. At each element `x`, compute the complement `target - x` and check
whether it's already a key in the dict — if it is, the current index and the
stored index for the complement are the answer. Otherwise, record `x` at the
current index and move on.

This works because by the time the loop reaches index `i`, the dict holds
every earlier element. If a valid pair exists, one of its two elements comes
first in the array, and when the loop reaches the *second* element, the
first is guaranteed to already be in the dict — so the complement check
always fires at the later of the two matching indices. Checking the
complement *before* inserting the current value is what prevents matching an
element with itself. This turns the brute-force O(n²) "check every pair"
approach into a single O(n) pass, since each complement check is an O(1)
average dict lookup instead of a nested loop over the rest of the array.

## Edge Cases

- **Duplicate values that sum to target** (e.g. `[3,3]`, target `6`) — the
  first `3` is stored before the second `3` is processed, so the complement
  check on the second `3` finds the first one's index. The pair uses two
  distinct indices, never the same element twice.
- **Negative numbers** — dict keys and arithmetic work identically for
  negative ints, no special-casing needed.
- **Answer at the very end of the array** — no different from any other
  position; the dict has accumulated every prior element regardless of
  where the match occurs.
- **Large magnitude values** — Python ints have arbitrary precision, so
  `target - x` never overflows.

## Complexity

- **Time:** O(n) — one pass, O(1) average per dict lookup/insert.
- **Space:** O(n) — the dict holds up to n values before a match is found.

[Category Index](../README.md) | [Next ->](../contains-duplicate/README.md)
