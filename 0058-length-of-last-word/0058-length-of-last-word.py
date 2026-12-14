class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        word=s.split()
        h=word[-1]
        return len(h)