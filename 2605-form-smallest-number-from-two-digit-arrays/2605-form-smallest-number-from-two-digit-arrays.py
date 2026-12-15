class Solution:
    def minNumber(self, nums1: list[int], nums2: list[int]) -> int:
        ans=[]
        for i in nums2:
            if i in nums1:
                ans.append(i)
        h=len(ans)
        if h>0:
            return min(ans)
        else:
            o=str(min(nums1))
            p=str(min(nums2))
            log=[o,p]
            a=str(min(log))
            b=str(max(log))
            return int(a+b)