class Node:
    def __init__(self, val: int, next: "Node | None" = None, random: "Node | None" = None):
        self.val = val
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: "Node | None") -> "Node | None":
        if head is None:
            return None

        clones: dict[Node, Node] = {}
        node = head
        while node is not None:
            clones[node] = Node(node.val)
            node = node.next

        node = head
        while node is not None:
            clones[node].next = clones.get(node.next)
            clones[node].random = clones.get(node.random)
            node = node.next

        return clones[head]


def build_list(pairs: list[list]) -> "Node | None":
    if not pairs:
        return None
    nodes = [Node(val) for val, _ in pairs]
    for i, node in enumerate(nodes):
        node.next = nodes[i + 1] if i + 1 < len(nodes) else None
    for i, (_, rand_idx) in enumerate(pairs):
        nodes[i].random = nodes[rand_idx] if rand_idx is not None else None
    return nodes[0]


def to_pairs(head: "Node | None") -> list[list]:
    nodes = []
    node = head
    while node is not None:
        nodes.append(node)
        node = node.next
    index = {n: i for i, n in enumerate(nodes)}
    return [[n.val, index[n.random] if n.random is not None else None] for n in nodes]


if __name__ == "__main__":
    sol = Solution()

    original = [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]
    head = build_list(original)
    cloned = sol.copyRandomList(head)
    assert to_pairs(cloned) == original

    # ensure a true deep copy: no shared node objects with the original
    orig_ids = set()
    n = head
    while n is not None:
        orig_ids.add(id(n))
        n = n.next
    c = cloned
    while c is not None:
        assert id(c) not in orig_ids
        c = c.next

    assert to_pairs(sol.copyRandomList(build_list([[1, 1], [2, 1]]))) == [[1, 1], [2, 1]]
    assert to_pairs(sol.copyRandomList(build_list([[3, None], [3, 0], [3, None]]))) == [
        [3, None],
        [3, 0],
        [3, None],
    ]
    assert sol.copyRandomList(None) is None

    print("ok")
