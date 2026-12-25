class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        n = min(n, 6)
        seen = set()
        for mask in range(16):
            bits = bin(mask).count('1')
            if bits % 2 != presses % 2 or bits > presses:
                continue
            bulbs = []
            for i in range(1, n + 1):
                state = 1
                if mask & 1:
                    state ^= 1
                if mask & 2 and i % 2 == 0:
                    state ^= 1
                if mask & 4 and i % 2 == 1:
                    state ^= 1
                if mask & 8 and i % 3 == 1:
                    state ^= 1
                bulbs.append(state)
            seen.add(tuple(bulbs))
        return len(seen)
