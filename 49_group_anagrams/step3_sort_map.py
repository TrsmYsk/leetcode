from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        sorted_to_anagrams = defaultdict(list)
        for word in strs:
            sorted_word = "".join(sorted(word))
            sorted_to_anagrams[sorted_word].append(word)
        return list(sorted_to_anagrams.values())
