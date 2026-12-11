

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = []
        anagramMap = {}
        for s in strs:
            charMap = [0] * 26
            for char in s:
                charMap[ord(char) - ord('a')] += 1
            key = tuple(charMap)
            if key in anagramMap.keys():
                anagramMap[key].append(s)
            else:
                anagramMap[key] = [s]
        return [anagramList for anagramList in anagramMap.values()]