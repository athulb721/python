class Solution(object):
    def combine(self, n, k):
        res = []
        def backtrack(pos, curr):
            if len(curr) > k:
                return
            if pos == n:
                if len(curr) == k:
                    res.append(list(curr))
                return
            curr.append(pos + 1)
            backtrack(pos + 1, curr)
            curr.pop()
            backtrack(pos + 1, curr)
        backtrack(0, [])
        return res

s = Solution()
n = 4
k = 2
print(s.combine(n, k))  
