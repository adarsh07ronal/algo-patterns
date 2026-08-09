# Hashing (Dict & Set)

## Pattern

Hashing solves a huge class of interview problems by trading space for time: instead of comparing every pair of elements to answer "have I seen this?" or "what pairs with this?", you store what you've seen so far in a hash table and ask it directly. A hash table computes a numeric hash from a key and uses it to jump straight to the right bucket, so insert, lookup, and delete are all O(1) on average — independent of how many items are already stored. That's the entire payoff of this pattern: it collapses an O(n) linear scan (or an O(n²) nested-loop comparison) down to a single O(1) operation, repeated n times for O(n) total.

Python gives you two hash-table types, and picking the right one is the first decision in almost every problem: a **`dict`** when you need to associate a value with a key (a count, an index, a computed result), and a **`set`** when you only need to know whether something exists at all, with no associated data. Both require their keys/elements to be hashable — immutable types like `int`, `str`, `tuple`, and `frozenset` qualify; `list`, `dict`, and plain `set` do not, which is exactly why `tuple(sorted(word))` shows up so often as a dict key when a `list` would be the natural-but-illegal choice.

Reach for this pattern when a brute-force solution's bottleneck is a repeated "does X exist among the items I've already processed" or "what value is associated with X" check. The signature setups are: complement search (Two Sum — "does `target - x` exist?"), frequency counting (anagrams, majority element), deduplication, grouping by a computed key, and prefix/running-value lookups (subarray sum, longest run). If the brute force is checking every pair, a hash table storing one side of the comparison almost always turns it into a single pass.

The trade-off to name out loud in an interview: hashing costs O(n) extra space to buy that O(1) lookup. If an interviewer pushes for O(1) space, hashing usually isn't the intended answer — that's a cue to look for a two-pointer, sorting, or bit-manipulation trick instead.

**[Interview cheatsheet: dict/set operations, common patterns, and bonus data structures](./interview-cheatsheet.md)**

## Problems

| Difficulty | Problem | Notes |
|---|---|---|
| Easy | [Two Sum](./two-sum/README.md) | Complement lookup in a single pass using a value→index map |
| Easy | [Contains Duplicate](./contains-duplicate/README.md) | Set membership as an O(1) "have I seen this?" check |
| Medium | [Group Anagrams](./group-anagrams/README.md) | Canonical key (sorted string) groups words in a dict of lists |
| Medium | [Longest Consecutive Sequence](./longest-consecutive-sequence/README.md) | Set membership turns run-detection into O(n) by only starting a walk at run heads |
| Medium | [Subarray Sum Equals K](./subarray-sum-equals-k/README.md) | Prefix-sum counts stored in a dict turn subarray search into O(n) |
| Medium | [Copy List with Random Pointer](./copy-list-with-random-pointer/README.md) | Dict maps original nodes to their clones for O(1) pointer stitching |
| Medium | [LRU Cache](./lru-cache/README.md) | Dict + doubly linked list (`OrderedDict`) for O(1) get/put with eviction order |

[<- Back to repo root](../README.md)
