class Solution:
    def isThree(self, n: int) -> bool:
        ans=[]
        for i in range(1,n+1):
            if n%i==0:
                ans.append(i)
        h=len(ans)
        if h==3:
            return True
        else:
            return False