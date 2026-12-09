class Solution():
    def containsDuplicate(self,nums):
        seen={}
        for num in nums:
            if num in seen:
                return True
            seen[num]=1
        return False
    
nums=[2,7,11,15,15]
s=Solution()
print(s.containsDuplicate(nums))