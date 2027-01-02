from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        count_to_anagrams = defaultdict(list)
        num_lowers = 26
        code_point_a = ord('a')

        for word in strs:
            if word != "" and not word.isalpha():
                raise ValueError
            count = [0] * num_lowers
            lowered = word.lower()
            for ch in lowered:
                count[ord(ch) - code_point_a] += 1
            count_to_anagrams[tuple(count)].append(word)
        return list(count_to_anagrams.values())
