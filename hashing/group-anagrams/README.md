# Group Anagrams (Medium)

## Problem

Given an array of strings `strs`, group the anagrams together. Return the
answer in any order (both the order of the groups and the order of words
within a group are unconstrained).

**Example 1:**

```
Input: strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
```

**Example 2:**

```
Input: strs = [""]
Output: [[""]]
```

**Example 3:**

```
Input: strs = ["a"]
Output: [["a"]]
```

**Constraints:**
- `1 <= strs.length <= 10^4`
- `0 <= strs[i].length <= 100`
- `strs[i]` consists of lowercase English letters.

## Approach

Two words are anagrams of each other exactly when they contain the same
multiset of characters. Build a `defaultdict(list)` mapping a canonical
representation of that multiset to the list of words sharing it — the
sorted string (`"".join(sorted(word))`) is a simple canonical key, since two
strings are anagrams if and only if sorting both produces the same result.
Walk the input once, append each word under its sorted-key bucket, and
return the dict's values as the final grouping.

This is correct because the sorted key is a bijection between "character
multiset" and "canonical string" — any two words that are anagrams collide
on the same key, and any two that aren't never do. It's efficient because
dict insertion is O(1) average, so building all the groups costs one pass
over the input plus the cost of computing each key, rather than comparing
every pair of words directly (which would be O(n²) comparisons, each
itself doing O(k) work).

## Edge Cases

- **Empty string `""`** — its sorted key is also `""`, so multiple empty
  strings correctly group together.
- **Single-character words** — trivially grouped by that one character.
- **A word with no anagram partner** — forms its own singleton group, same
  as any other key with one word under it.
- **All words identical** — all share the same sorted key and land in one
  group.

## Complexity

- **Time:** O(n * k log k) — n words, each of length up to k, and sorting
  each word costs O(k log k). (A 26-count-tuple key trades this for
  O(n * k) if the sort cost matters.)
- **Space:** O(n * k) — storing every word plus its key.

[<- Previous](../contains-duplicate/README.md) | [Category Index](../README.md) | [Next ->](../longest-consecutive-sequence/README.md)
