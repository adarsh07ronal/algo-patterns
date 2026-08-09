from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache: OrderedDict[int, int] = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)


if __name__ == "__main__":
    lru = LRUCache(2)
    lru.put(1, 1)
    lru.put(2, 2)
    assert lru.get(1) == 1
    lru.put(3, 3)  # evicts key 2 (LRU)
    assert lru.get(2) == -1
    lru.put(4, 4)  # evicts key 1 (LRU)
    assert lru.get(1) == -1
    assert lru.get(3) == 3
    assert lru.get(4) == 4

    single = LRUCache(1)
    single.put(1, 1)
    single.put(2, 2)  # evicts key 1
    assert single.get(1) == -1
    assert single.get(2) == 2

    overwrite = LRUCache(2)
    overwrite.put(1, 1)
    overwrite.put(2, 2)
    overwrite.put(1, 10)  # update value, must not evict
    assert overwrite.get(1) == 10
    assert overwrite.get(2) == 2

    print("ok")
