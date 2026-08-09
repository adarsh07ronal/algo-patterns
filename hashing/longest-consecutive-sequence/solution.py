class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set = set(nums)
        longest = 0
        for n in num_set:
            if n - 1 in num_set:
                continue  # not a run start; it'll be counted from its true start
            length = 1
            while n + length in num_set:
                length += 1
            longest = max(longest, length)
        return longest


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestConsecutive([100, 4, 200, 1, 3, 2]) == 4
    assert sol.longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    assert sol.longestConsecutive([]) == 0
    assert sol.longestConsecutive([5, 5, 5]) == 1
    assert sol.longestConsecutive([1, 2, 0, 1]) == 3
    print("ok")
