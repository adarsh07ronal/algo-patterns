# LRU Cache (Medium)

## Problem

Design a data structure that implements a Least Recently Used (LRU) cache
with the following operations, both required to run in O(1) average time:

- `LRUCache(capacity)` — initialize the cache with a positive size limit.
- `get(key)` — return the value for `key` if it exists, else `-1`. This
  also marks `key` as most recently used.
- `put(key, value)` — insert or update the value for `key`. If this would
  exceed `capacity`, evict the least recently used key first.

**Example:**

```
LRUCache cache = new LRUCache(2)
cache.put(1, 1)   # cache: {1=1}
cache.put(2, 2)   # cache: {1=1, 2=2}
cache.get(1)      # returns 1, and 1 is now most recently used
cache.put(3, 3)   # evicts key 2 (the LRU key); cache: {1=1, 3=3}
cache.get(2)      # returns -1 (not found)
cache.put(4, 4)   # evicts key 1 (the LRU key); cache: {4=4, 3=3}
cache.get(1)      # returns -1 (not found)
cache.get(3)      # returns 3
cache.get(4)      # returns 4
```

**Constraints:**
- `1 <= capacity <= 3000`
- `0 <= key <= 10^4`
- `0 <= value <= 10^5`
- At most `2 * 10^5` calls total to `get` and `put`.

## Approach

Use `collections.OrderedDict`, which is a dict that also remembers
insertion order and supports two O(1) operations a plain dict lacks:
`move_to_end(key)` (re-insert an existing key at the end) and
`popitem(last=False)` (pop from the front). Treat the end of the
`OrderedDict` as "most recently used" and the front as "least recently
used."

On `get`: if the key isn't present, return `-1`. Otherwise, call
`move_to_end(key)` (it was just used, so it moves to the recent end) and
return its value. On `put`: if the key already exists, move it to the end
first; either way, assign `self.cache[key] = value` (which inserts at the
end for a new key); if this pushes the size past `capacity`, evict with
`popitem(last=False)`, which removes the true least-recently-used entry.

Every one of these — membership check, lookup, move-to-end, insert-at-end,
pop-from-front — is O(1) because `OrderedDict` is backed by both a hash
table (O(1) key lookup) and a doubly linked list (O(1) reordering without
shifting elements, unlike a list). That combination — hash-table lookup
*plus* cheap reordering — is precisely what this problem is testing
whether you reach for. (A plain `dict` paired with a hand-rolled doubly
linked list achieves the same bounds and is the fallback if `OrderedDict`
isn't allowed.)

## Edge Cases

- **`get` on a missing key** — returns `-1` and must not alter the cache's
  order (no `move_to_end` call happens on a miss).
- **`put` on an already-existing key** — must update the value *and*
  refresh its recency by moving it to the end, not just overwrite the
  value in place and leave its old position.
- **`capacity == 1`** — every `put` after the first must evict the single
  existing entry before inserting.
- **`put` that overwrites an existing key while the cache is already at
  capacity** — must not evict anything, since the total key count doesn't
  grow; checking "does the key already exist" must happen before the
  "over capacity" eviction check.

## Complexity

- **Time:** O(1) average per `get`/`put` call.
- **Space:** O(capacity) — the cache never holds more than `capacity`
  entries.

[<- Previous](../copy-list-with-random-pointer/README.md) | [Category Index](../README.md)
