from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        count_to_anagrams = defaultdict(list)
        point_a = ord('a')
        num_lowers = ord('z') - point_a + 1

        for word in strs:
            if word != "" and not word.isalpha():
                raise ValueError

            count = [0] * num_lowers
            lowered = word.lower()
            for ch in word:
                count[ord(ch) - point_a] += 1
            count_to_anagrams[tuple(count)].append(word)
        return list(count_to_anagrams.values())
