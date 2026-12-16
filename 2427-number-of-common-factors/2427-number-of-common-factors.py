class Solution:
    def commonFactors(self, a: int, b: int) -> int:
        ans1 = []
        ans2 = []
        count = 0

        for i in range(1, a + 1):
            if a % i == 0:
                ans1.append(i)

        for i in range(1, b + 1):
            if b % i == 0:
                ans2.append(i)

        for i in ans2:
            if i in ans1:
                count += 1

        return count