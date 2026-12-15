class Solution:
    def averageValue(self, nums: list[int]) -> int:
        ans=[]
        for i in range(len(nums)):
            if nums[i]%3==0 and nums[i]%2==0:
                ans.append(nums[i])
        h=sum(ans)
        g=len(ans)
        if g==0:
            return 0
        else:
            f=h//g
            return f