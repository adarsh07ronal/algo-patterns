# Subarray Sum Equals K (Medium)

## Problem

Given an array of integers `nums` and an integer `k`, return the total
number of subarrays whose sum equals `k`.

**Example 1:**

```
Input: nums = [1,1,1], k = 2
Output: 2
```

**Example 2:**

```
Input: nums = [1,2,3], k = 3
Output: 2
Explanation: [1,2] and [3] both sum to 3.
```

**Constraints:**
- `1 <= nums.length <= 2 * 10^4`
- `-1000 <= nums[i] <= 1000`
- `-10^7 <= k <= 10^7`

## Approach

Let `prefix[i]` be the sum of the first `i` elements (`prefix[0] = 0`). The
sum of any subarray `nums[i..j-1]` equals `prefix[j] - prefix[i]`. Wanting
that difference to equal `k` means, for each `j`, counting how many earlier
indices `i` satisfy `prefix[i] = prefix[j] - k`.

Walk the array while maintaining a running prefix sum and a dict that counts
how many times each prefix-sum value has occurred so far, seeded with
`{0: 1}` to account for subarrays that start at index 0. At each step,
before recording the current prefix sum, look up how many earlier prefix
sums equal `current_prefix - k` — that count is exactly the number of
subarrays ending here that sum to `k`, since each matching earlier index
gives one valid subarray. Add that count to the running total, then record
the current prefix sum. This turns the brute-force O(n²) "sum every
subarray" approach into a single O(n) pass, because "how many earlier
prefixes make this work" becomes an O(1) average dict lookup instead of a
second loop.

## Edge Cases

- **`k = 0` with runs of zeros** — handled without special-casing; repeated
  prefix sums (including repeated zero sums) accumulate correctly in the
  count dict.
- **Negative numbers in `nums`** — the running prefix sum can decrease and
  revisit earlier values; the dict naturally counts however many times
  each value has occurred, positive or negative direction.
- **A single element equal to `k`** — caught by the pre-seeded
  `prefix_counts[0] = 1`, which represents the empty prefix before any
  elements are added.
- **No subarray sums to `k`** — the total simply never increments and
  stays 0.

## Complexity

- **Time:** O(n) — one pass, O(1) average per dict lookup/update.
- **Space:** O(n) — the prefix-sum count dict can hold up to n+1 distinct
  values.

[<- Previous](../longest-consecutive-sequence/README.md) | [Category Index](../README.md) | [Next ->](../copy-list-with-random-pointer/README.md)
