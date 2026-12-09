class Solution(object):
    def mccarthy91(self,n):
        if n > 100:
            return n - 10
        return self.mccarthy91(self.mccarthy91(n + 11))


s = Solution()
n = 8
print(s.mccarthy91(n)) 