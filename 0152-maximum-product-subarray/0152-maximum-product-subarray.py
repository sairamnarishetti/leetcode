class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        c_max = nums[0]
        c_min = nums[0]
        res = nums[0]
        for i in range(1,len(nums)):
            num = nums[i]
            a = num
            b = num * c_max
            c = num * c_min
            c_max = max(a,b,c)
            c_min = min(a,b,c)
            res = max(res,c_max)
        return res