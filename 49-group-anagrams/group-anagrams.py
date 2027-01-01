class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagram = defaultdict(list)

        for word in strs:
            ana = sorted(word)
            ana = "".join(ana)
            anagram[ana].append(word)
        res = list(anagram.values())

        return res