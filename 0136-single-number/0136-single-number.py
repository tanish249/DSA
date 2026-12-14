class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        count=0
        for i in range(len(nums)):
            count=count^nums[i]
        return count
        
        