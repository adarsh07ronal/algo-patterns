# Hashing (Dict & Set): How to Remember and Code It in an Interview

The one question that matters: **do I need to remember a value *for* each key (mapping), or just remember *which* values I've seen (membership)?** The first is a `dict`, the second is a `set`. Both are hash tables under the hood, so both give O(1) average add/remove/lookup — that O(1) is the entire reason this pattern exists: it turns "have I seen this?" or "what goes with this?" from an O(n) scan into a single hash lookup.

This file is a quick-reference you can scan top to bottom before an interview, organized as chapters. Every operation below is standard library, Python 3.9+.

## Chapter 1: Dictionaries

### 1.1 Create

```python
d = {}                          # empty dict
d = {"a": 1, "b": 2}            # literal
d = dict(a=1, b=2)              # kwargs
d = dict.fromkeys(["a", "b"], 0)  # {"a": 0, "b": 0} — same default for every key
d = {k: v for k, v in pairs}    # dict comprehension
```

### 1.2 Add / update

```python
d["c"] = 3                # insert or overwrite
d.update({"c": 3, "d": 4})   # bulk update from another dict/iterable of pairs
d.update(c=3, d=4)           # bulk update from kwargs
d |= {"c": 3}                 # merge in place (3.9+)
d2 = d1 | {"c": 3}            # merge into a NEW dict, d1 unchanged (3.9+)
d.setdefault("c", []).append(3)  # get-or-insert-default in one call — the classic "grouping" move
```

`setdefault(key, default)` returns `d[key]` if present, otherwise inserts `default` under `key` and returns it. This is the single most useful dict method for building `{key: [items]}` groupings without checking `if key not in d` every time.

### 1.3 Delete

```python
del d["a"]           # KeyError if missing
d.pop("a")            # KeyError if missing, returns the removed value
d.pop("a", None)      # no error — returns None if missing, this is the safe form
d.popitem()            # removes and returns the LAST-inserted (key, value) pair (LIFO, 3.7+)
d.clear()               # empty the whole dict
```

### 1.4 Lookup / membership

```python
d["a"]                 # KeyError if missing
d.get("a")             # None if missing
d.get("a", 0)          # 0 if missing — the safe form, avoids a separate "in" check
"a" in d                # O(1) average — checks KEYS only
"a" in d.values()      # O(n) — checking values is a linear scan, not a hash lookup
```

### 1.5 Max / min

The subtlety in interviews is almost always "max/min of what — keys, or values?"

```python
d = {"a": 3, "b": 1, "c": 5}

max(d)                        # 'c'  — max KEY (dict is iterable over keys)
max(d, key=d.get)             # 'c'  — key that has the max VALUE
max(d.values())               # 5    — the max value itself
max(d.items(), key=lambda kv: kv[1])   # ('c', 5) — (key, value) pair with the max value
```

`min(...)` mirrors all four forms exactly. `key=d.get` is the pattern to memorize: it tells `max`/`min` to rank keys by their looked-up value instead of the key itself.

### 1.6 Iterate / sort

```python
for k in d: ...                       # keys
for k, v in d.items(): ...            # key-value pairs (most common in interviews)
for v in d.values(): ...              # values only

sorted(d.items(), key=lambda kv: kv[1])                 # by value, ascending
sorted(d.items(), key=lambda kv: kv[1], reverse=True)    # by value, descending
sorted(d.items(), key=lambda kv: (-kv[1], kv[0]))        # by value desc, tie-break by key asc
```

Regular `dict` has preserved insertion order since Python 3.7 — you don't need `OrderedDict` just to iterate in insertion order anymore (you do still need it for `move_to_end`, see Chapter 5).

### 1.7 Complexity (average case; all hash-table ops degrade to O(n) worst case on pathological hash collisions, which you can ignore in interviews)

| Operation | Average |
|---|---|
| `d[k] = v` (insert/update) | O(1) |
| `d[k]` / `d.get(k)` (lookup) | O(1) |
| `k in d` (membership) | O(1) |
| `del d[k]` / `d.pop(k)` | O(1) |
| iterate all items | O(n) |

## Chapter 2: Sets

### 2.1 Create

```python
s = set()                 # empty set — {} is an empty DICT, not a set, a classic gotcha
s = {1, 2, 3}              # literal
s = set(some_list)          # from any iterable — also dedupes it
s = {x * 2 for x in range(5)}  # set comprehension
frozen = frozenset({1, 2, 3})   # immutable + hashable — usable as a dict key or set element
```

### 2.2 Add / delete

```python
s.add(4)              # insert one element (no-op if already present, no error)
s.update([4, 5, 6])    # insert many

s.remove(4)            # KeyError if not present
s.discard(4)            # no error if not present — the safe form
s.pop()                  # removes and returns an ARBITRARY element (sets are unordered); KeyError if empty
s.clear()                 # empty the whole set
```

### 2.3 Membership

```python
4 in s        # O(1) average — this is the entire reason to reach for a set
```

### 2.4 Max / min

```python
s = {5, 1, 9, 3}
max(s)   # 9
min(s)   # 1
```

Unlike a sorted structure, a set gives no shortcut here — `max`/`min` on a set is an O(n) scan, same as on a list. Reach for a set for membership, not for order statistics.

### 2.5 Set algebra — the reason sets exist beyond deduplication

```python
a, b = {1, 2, 3}, {2, 3, 4}

a | b   # union: {1, 2, 3, 4}
a & b   # intersection: {2, 3}
a - b   # difference (in a, not in b): {1}
a ^ b   # symmetric difference (in exactly one): {1, 4}

a.union(b); a.intersection(b); a.difference(b); a.symmetric_difference(b)   # method forms

a |= b   # in-place union (also: a.update(b))
a &= b   # in-place intersection (also: a.intersection_update(b))
a -= b   # in-place difference (also: a.difference_update(b))
a ^= b   # in-place symmetric difference (also: a.symmetric_difference_update(b))

a.issubset(b); a <= b        # every element of a is in b
a.issuperset(b); a >= b       # every element of b is in a
a.isdisjoint(b)                 # a and b share no elements
```

### 2.6 Complexity

| Operation | Average |
|---|---|
| `s.add(x)` / `s.discard(x)` | O(1) |
| `x in s` (membership) | O(1) |
| `a \| b`, `a & b`, `a - b` | O(len(a) + len(b)) |
| iterate all elements | O(n) |

## Chapter 3: Interview Patterns Built on Dict/Set

These are the shapes that keep recurring — recognizing which one applies is 90% of the "hashing" pattern in an interview.

**Frequency counter** — dict mapping value → count. Foundation of anagram, majority-element, and "top K frequent" problems.
```python
freq = {}
for x in arr:
    freq[x] = freq.get(x, 0) + 1
```

**Complement lookup (Two Sum shape)** — for each element, check whether the value that would complete the answer has already been seen, *then* record the current element. Checking before inserting is what stops you from pairing an element with itself.
```python
seen = {}
for i, x in enumerate(nums):
    if target - x in seen:
        return [seen[target - x], i]
    seen[x] = i
```

**Grouping by a computed key** — bucket items under a canonical key (sorted string, tuple, rounded value, etc.) using `defaultdict(list)`.
```python
from collections import defaultdict
groups = defaultdict(list)
for word in words:
    groups["".join(sorted(word))].append(word)
```

**Deduplication while preserving order** — a set as a "have I emitted this already" guard, separate from the output list.
```python
seen, out = set(), []
for x in arr:
    if x not in seen:
        seen.add(x)
        out.append(x)
```

**Run/interval detection via "am I a start?"** — only walk forward from values whose predecessor is absent, which is what keeps the total work linear instead of quadratic (see Longest Consecutive Sequence).
```python
num_set = set(nums)
for n in num_set:
    if n - 1 not in num_set:   # n is a run start
        ...walk n, n+1, n+2... while present...
```

**Prefix-sum counts** — dict mapping prefix-sum value → how many times it's occurred, turning "does some earlier subarray sum work" into an O(1) lookup instead of recomputing sums (see Subarray Sum Equals K).
```python
from collections import defaultdict
prefix_counts = defaultdict(int)
prefix_counts[0] = 1
running, total = 0, 0
for x in nums:
    running += x
    total += prefix_counts[running - k]
    prefix_counts[running] += 1
```

**Visited set for traversal** — every BFS/DFS needs an O(1) "have I queued/visited this node already" check; a set (or dict, if you need to store extra info per node) is that check.

**Identity mapping for graph/pointer cloning** — dict mapping original object → its clone, so that when a later pointer references an object you've already cloned, you look up the clone instead of re-creating it (see Copy List with Random Pointer, and Clone Graph in the DFS category).

## Chapter 4: Bonus Data Structures Worth Knowing Cold

These live in the standard library and either build on hashing directly or show up constantly alongside it.

**`collections.Counter`** — a dict subclass purpose-built for frequency counting.
```python
from collections import Counter
c = Counter(["a", "b", "a", "c", "a"])   # Counter({'a': 3, 'b': 1, 'c': 1})
c.most_common(2)                           # [('a', 3), ('b', 1)] — top K by count, O(n log k)
c["z"]                                       # 0 — missing keys default to 0 instead of KeyError
c1 + c2; c1 - c2; c1 & c2; c1 | c2          # elementwise count math (- and & drop non-positive results)
list(c.elements())                          # ['a','a','a','b','c'] — expand counts back into items
```

**`collections.defaultdict`** — a dict that auto-creates a default value on first access to a missing key, eliminating `if key not in d: d[key] = ...` boilerplate.
```python
from collections import defaultdict
groups = defaultdict(list)   # missing key -> []
counts = defaultdict(int)     # missing key -> 0
graph = defaultdict(set)       # missing key -> set() — great for adjacency lists
```

**`collections.OrderedDict`** — a dict that additionally supports `move_to_end(key)` and `popitem(last=False)` to pop from the *front*. Regular dicts already preserve insertion order, but only `OrderedDict` lets you cheaply re-order or pop-from-front — which is exactly the O(1) "bump to most-recently-used" / "evict least-recently-used" operation an LRU cache needs.
```python
from collections import OrderedDict
od = OrderedDict()
od["a"] = 1
od.move_to_end("a")        # move to the most-recently-used end
od.popitem(last=False)      # evict the least-recently-used (front) entry
```

**`collections.deque`** — a double-ended queue with O(1) append/pop on *both* ends (a list is O(1) only at the right end, O(n) at the left). Use it for BFS queues and sliding-window problems that need to drop from the front.
```python
from collections import deque
q = deque([1, 2, 3])
q.append(4); q.appendleft(0)   # O(1) each
q.pop(); q.popleft()             # O(1) each
```

**`heapq`** — a binary min-heap built on a plain list. For "top K" / "kth largest" problems. Python only gives you a min-heap, so negate values (or push tuples) to simulate a max-heap.
```python
import heapq
h = [5, 1, 9, 3]
heapq.heapify(h)                  # O(n), in place
heapq.heappush(h, 4)               # O(log n)
heapq.heappop(h)                    # O(log n), pops the smallest
heapq.nlargest(2, h)                 # [9, 5] — O(n log k), no need to sort everything
heapq.nsmallest(2, h)                 # [1, 3]
```

**`bisect`** — binary search helpers for a list kept sorted. O(log n) to find an insertion point, but O(n) to actually insert (shifting elements) — know that trade-off before reaching for it over a dict/set.
```python
import bisect
arr = [1, 3, 4, 7]
bisect.bisect_left(arr, 4)     # 2 — leftmost valid insert index for 4
bisect.insort(arr, 5)           # inserts 5 in sorted position, O(n) due to the shift
```

**`functools.lru_cache`** — a decorator that memoizes a function's return values in a dict keyed by its arguments. The fastest way to turn a naive recursive solution into a memoized one in an interview, when you're allowed to use it.
```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
```

## Chapter 5: Decision Checklist

1. **Do I need to look something up by a key, or just check "have I seen this value"?** — mapping → `dict`; pure membership → `set`.
2. **Am I about to write a nested loop to compare every pair?** — that's almost always the signal to trade space for time: store one side in a dict/set first, then do a single pass checking the other side against it.
3. **Am I grouping items by some derived property?** — `defaultdict(list)` keyed by a canonical form (sorted chars, rounded value, normalized string).
4. **Do I need counts, not just presence?** — reach for `Counter` over a hand-rolled dict; you get `most_common()` for free.
5. **Do I need insertion/recency order on top of O(1) lookup?** — `dict` alone preserves insertion order; `OrderedDict` if you also need `move_to_end`/pop-from-front (LRU-style); `deque` if you need O(1) push/pop at both ends without keying by anything.
6. **Am I about to compute a running/cumulative value (sum, XOR, count) and ask "has this exact value occurred before"?** — that's the prefix-sum-in-a-dict shape.
7. **State the trade-off out loud:** hashing turns O(n) or O(n²) time into O(n) by spending O(n) extra space. If an interviewer asks for O(1) space, hashing is usually not the intended answer — look for a two-pointer or in-place bit-manipulation trick instead.

[<- Back to Hashing index](./README.md)
