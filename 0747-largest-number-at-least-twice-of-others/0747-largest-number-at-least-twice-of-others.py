class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        arr=nums.copy()
        arr.sort()
        h=arr[-2]
        g=arr[-1]
        if g>=h*2:
            return nums.index(g)
        else:
            return -1