class Solution:
    def reverseWords(self, s: str) -> str:
        num=s.split()
        
        left=0
        right=len(num)-1

        while left<right:
            num[left],num[right]=num[right],num[left]

            left +=1
            right -=1
        h=" ".join(map(str,num))
        return h