from collections import defaultdict


class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        prefix_counts: dict[int, int] = defaultdict(int)
        prefix_counts[0] = 1
        prefix_sum = 0
        total = 0
        for x in nums:
            prefix_sum += x
            total += prefix_counts[prefix_sum - k]
            prefix_counts[prefix_sum] += 1
        return total


if __name__ == "__main__":
    sol = Solution()
    assert sol.subarraySum([1, 1, 1], 2) == 2
    assert sol.subarraySum([1, 2, 3], 3) == 2
    assert sol.subarraySum([1, -1, 0], 0) == 3
    assert sol.subarraySum([3, 4, 7, 2, -3, 1, 4, 2], 7) == 4
    assert sol.subarraySum([-1, -1, 1], 0) == 1
    print("ok")
