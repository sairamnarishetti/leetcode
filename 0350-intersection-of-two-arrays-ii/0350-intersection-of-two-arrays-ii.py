class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:

            # freq = {}
            # for num in nums1:
            #     freq[num] = freq.get(num, 0) + 1
            # result = []
            # for num in nums2:
            #     if num in freq and freq[num] > 0:
            #         result.append(num)
            #         freq[num] -= 1

            # return result

        nums1,nums2 = sorted(nums1),sorted(nums2)
        p1 = p2 = 0
        n,m = len(nums1),len(nums2)
        res=[]
        while p1 < n and p2 < m:
            if nums1[p1] == nums2[p2]:
                res.append(nums1[p1])
                p1 +=1
                p2 += 1
                continue
            if nums1[p1] > nums2[p2]:
                p2 +=1
            else:
                p1 +=1
        return res


