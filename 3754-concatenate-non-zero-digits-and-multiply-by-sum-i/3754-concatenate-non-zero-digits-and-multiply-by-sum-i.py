class Solution:
    def sumAndMultiply(self, n: int) -> int:
        nums=list(map(int,str(n)))
        ans=[]
        for i in range(len(nums)):
            if nums[i]!=0:
                ans.append(nums[i])
        h=sum(ans)
        if len(ans)==0:
            return 0*h
        else:
            g=int("".join(map(str,ans)))
            return h*g