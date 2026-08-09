# Copy List with Random Pointer (Medium)

## Problem

A linked list of length `n` has each node holding an additional `random`
pointer, which may point to any node in the list (or `null`). Construct a
deep copy of the list: the copy must consist of exactly `n` brand-new
nodes, where each new node's value equals its corresponding original
node's value, and both `next` and `random` point into the *new* list,
mirroring the pointer structure of the original.

Nodes are represented as `[val, random_index]` pairs, where `random_index`
is the index of the node the `random` pointer targets, or `null`.

**Example 1:**

```
Input: head = [[7,null],[13,0],[11,4],[10,2],[1,0]]
Output: [[7,null],[13,0],[11,4],[10,2],[1,0]]
```

**Example 2:**

```
Input: head = [[1,1],[2,1]]
Output: [[1,1],[2,1]]
```

**Constraints:**
- `0 <= n <= 1000`
- `-10^4 <= Node.val <= 10^4`
- `Node.random` is `null` or points to a node in the list.

## Approach

Use a dict mapping original node → clone node, built in two passes. Pass
one walks the original list and, for each node, creates a clone holding
just the value (`next`/`random` left unset), recording `original -> clone`
in the dict as it goes. Pass two walks the original list again; for each
original node, set `clone.next = clones.get(original.next)` and
`clone.random = clones.get(original.random)` (using `.get`, which returns
`None` for a `None` key, so no pointer needs special-casing).

This works because `random` can jump anywhere in the list, forwards or
backwards, so there's no way to stitch it correctly while only having
visited nodes sequentially once — the dict gives O(1) average lookup from
*any* original node to its already-created clone, regardless of where
that clone was made. Splitting into two passes guarantees every clone
exists (from pass one) before any pointer tries to reference it (in pass
two), so no forward reference is ever missing from the dict.

## Edge Cases

- **Empty list** (`head` is `None`) — return `None` immediately, no passes
  needed.
- **`random` pointing to `null`** — `clones.get(None)` returns `None`
  since `None` was never inserted as a key, so this needs no special case
  as long as `.get()` is used instead of `[]`.
- **A node's `random` pointing to itself** — already resolvable in pass
  two, since every clone (including this node's own) was created in pass
  one before any pointer is wired up.
- **Multiple nodes' `random` pointing to the same node** — the dict maps
  many original nodes to the same clone naturally; no extra logic needed
  for many-to-one references.

## Complexity

- **Time:** O(n) — two linear passes over the list.
- **Space:** O(n) — the dict holds one entry per node (the output list
  itself is required, not "extra," space).

[<- Previous](../subarray-sum-equals-k/README.md) | [Category Index](../README.md) | [Next ->](../lru-cache/README.md)
