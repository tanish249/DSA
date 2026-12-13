class Solution:
    def removeZeros(self, n: int) -> int:
        nums=list(map(int,str(n)))
        ans=[]
        for i in range(len(nums)-1):
            if nums[i]!=0:
                ans.append(nums[i])
        if nums[-1]!=0:
            ans.append(nums[-1])
        h=int("".join(map(str,ans)))
        return h
