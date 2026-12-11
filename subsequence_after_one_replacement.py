class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False

        # Prefix matching
        left = [m + 1] * (n + 1)
        left[0] = 0

        j = 0
        for i in range(m):
            if j < n and s[j] == t[i]:
                j += 1
                left[j] = i + 1

        if j == n:
            return True

        # Suffix matching
        right = [0] * (n + 1)
        right[n] = m

        j = n - 1
        for i in range(m - 1, -1, -1):
            if j >= 0 and s[j] == t[i]:
                right[j] = i
                j -= 1

        # Try replacing one character
        for i in range(n):
            if left[i] < right[i + 1]:
                return True

        return False
