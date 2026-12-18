class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        s = [0] * (n + 1)
        c = [0] * (n + 1)
        for i in range(n):
            s[i + 1] = s[i] + nums[i]
            c[i + 1] = c[i] + cost[i]
        INF = float('inf')
        prev = [INF] * (n + 1)
        prev[0] = 0
        ans = INF
        for t in range(1, n + 1):
            curr = [INF] * (n + 1)
            q = deque()
            for i in range(t, n + 1):
                j = i - 1
                if prev[j] != INF:
                    m = -c[j]
                    b = prev[j]
                    while len(q) >= 2:
                        m1, b1 = q[-2]
                        m2, b2 = q[-1]
                        if (b2 - b1) * (m2 - m) >= (b - b2) * (m1 - m2):
                            q.pop()
                        else:
                            break
                    q.append((m, b))
                x = s[i] + k * t
                while len(q) >= 2:
                    m1, b1 = q[0]
                    m2, b2 = q[1]

                    if m1 * x + b1 >= m2 * x + b2:
                        q.popleft()
                    else:
                        break
                if q:
                    m, b = q[0]
                    curr[i] = x * c[i] + m * x + b
            ans = min(ans, curr[n])
            prev = curr
        return ans
