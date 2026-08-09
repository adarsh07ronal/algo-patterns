# Contains Duplicate (Easy)

## Problem

Given an integer array `nums`, return `true` if any value appears at least
twice, and `false` if every element is distinct.

**Example 1:**

```
Input: nums = [1,2,3,1]
Output: true
```

**Example 2:**

```
Input: nums = [1,2,3,4]
Output: false
```

**Example 3:**

```
Input: nums = [1,1,1,3,3,4,3,2,4,2]
Output: true
```

**Constraints:**
- `1 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`

## Approach

Walk the array once while maintaining a set of values seen so far. For each
element, check membership in the set — if it's already there, a duplicate
has been found and the function can return immediately. Otherwise, add it
to the set and continue.

This is correct because a value repeats if and only if, at the moment of
its second occurrence, it is already a member of the set built from every
earlier element. Checking membership and inserting are both O(1) average
on a set, so scanning left to right and reacting the instant a repeat
appears is strictly better than the equivalent one-liner
`len(set(nums)) != len(nums)`, which always builds the full set and never
short-circuits on an early duplicate.

## Edge Cases

- **Single-element array** — no duplicate is possible; the loop finishes
  without a match and returns `false`.
- **All identical elements** — returns `true` as soon as the second element
  is checked, without scanning the rest.
- **Duplicate at the very end** — the set has accumulated every prior
  element by then, so it's still caught correctly; no different from any
  other position.
- **Extreme values** (`±10^9`) — Python sets hash ints directly with no
  overflow or precision concerns.

## Complexity

- **Time:** O(n) average — each element does O(1) average membership check
  plus insert.
- **Space:** O(n) worst case — if every element is distinct, the set grows
  to hold all of them.

[<- Previous](../two-sum/README.md) | [Category Index](../README.md) | [Next ->](../group-anagrams/README.md)
