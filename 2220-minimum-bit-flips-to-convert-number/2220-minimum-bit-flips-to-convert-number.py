class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        ans=start^goal
        h=(bin(ans)[2:])
        g=h.count("1")
        return g