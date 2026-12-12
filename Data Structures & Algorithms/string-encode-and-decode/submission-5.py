class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + ':' + s
        return res
    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            word = ""
            length = ""
            while s[i] != ':':
                length += s[i]
                i += 1
            length = int(length)
            i += 1
            for _ in range(length):
                word += s[i]
                i += 1
            res.append(word)
        return res

