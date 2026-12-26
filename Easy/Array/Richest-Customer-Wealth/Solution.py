class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        n = len(accounts)
        m = len(accounts[0])
        maxi=0
        for x in range(n):
            total = 0
            for y in range(m):
                total += accounts [x][y]
                maxi = max(maxi,total)
        return maxi

