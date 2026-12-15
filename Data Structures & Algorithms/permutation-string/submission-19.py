class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1Counter = [0] * 26
        s2Counter = [0] * 26
        l, r = 0, 0

        for char in s1:
            s1Counter[ord(char) - ord('a')] += 1

        for r in range(len(s2)):
            s2Counter[ord(s2[r]) - ord('a')] += 1
            if r - l + 1 > len(s1):
                s2Counter[ord(s2[l]) - ord('a')] -= 1
                l += 1
            if s1Counter == s2Counter:
                return True
        return False