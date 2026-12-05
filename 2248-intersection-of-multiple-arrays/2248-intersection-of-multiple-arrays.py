class Solution:
    def intersection(self, nums: list[list[int]]) -> list[int]:
        dic = {}
        for i in nums:
            for j in i:
                dic[j] = dic.get(j,0)+1
            res = []
            for j in dic:
                if dic[j] == len(nums):
                    res.append(j)
            res.sort()
        return res