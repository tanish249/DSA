class Solution:
    def findGCD(self, nums: list[int]) -> int:
        a=min(nums)
        b=max(nums)
        while a!=b:
            if b>a:
                b -=a
            else:
                a -=b
        return a