class Solution:
    def replaceDigits(self, s: str) -> str:
        res = list(s)
        for i in range(1, len(s), 2):
            shift = int(s[i])
            res[i] = chr(ord(s[i - 1]) + shift)
        return "".join(res)
