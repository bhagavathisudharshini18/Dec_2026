class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {num : i for i, num in enumerate(nums)}
        for x, y in operations:
            i = pos[x]
            nums[i] = y
            pos[y] = i
            del pos[x]
        return nums
