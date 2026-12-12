class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)
        x = 10**5
        a = nums[-1] * nums[-2] * x
        b = nums[0] * nums[1] * x
        c = nums[-1] * nums[0] * (-x)
        d = nums[-2] * nums[-1] * (-x)
        return max(a, b, c, d)
