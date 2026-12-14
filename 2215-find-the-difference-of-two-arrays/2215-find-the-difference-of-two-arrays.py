class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        ans1=[]
        ans2=[]
        for i in nums1:
            if i not in nums2:
                ans1.append(i)
        for j in nums2:
            if j not in nums1:
                ans2.append(j)
        o=list(set(ans1))
        p=list(set(ans2))
        h=[o,p]
        return h
    
    