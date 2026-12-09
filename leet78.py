class Solution(object):
    def backtrack(self, i, temp, nums, ans):
        n = len(nums)
        if i >= n:
            ans.append(list(temp)) 
            return
        temp.append(nums[i])
        self.backtrack(i + 1, temp, nums, ans)
        temp.pop()
        self.backtrack(i + 1, temp, nums, ans)

    def subsets(self, nums):
        ans = []
        temp = []
        self.backtrack(0, temp, nums, ans)
        return ans

s = Solution()
nums = [1, 2, 3]
print(s.subsets(nums))

