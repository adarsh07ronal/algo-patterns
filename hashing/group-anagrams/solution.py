from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups: dict[str, list[str]] = defaultdict(list)
        for word in strs:
            key = "".join(sorted(word))
            groups[key].append(word)
        return list(groups.values())


if __name__ == "__main__":
    sol = Solution()

    def normalize(result):
        return sorted(sorted(group) for group in result)

    result = sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    expected = [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]
    assert normalize(result) == normalize(expected)

    assert sol.groupAnagrams([""]) == [[""]]
    assert sol.groupAnagrams(["a"]) == [["a"]]

    result2 = sol.groupAnagrams(["abc", "cba", "bac", "xyz"])
    expected2 = [["abc", "cba", "bac"], ["xyz"]]
    assert normalize(result2) == normalize(expected2)

    print("ok")
