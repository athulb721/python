class Solution():
    def longestSubstr(self,str):
        left=0
        length=0
        hashSet=set()
        for right in range(len(str)):
            while str[right] in hashSet:
                hashSet.remove(str[left])
                left+=1
            hashSet.add(str[right])
            length=max(length,right-left+1)
        return length
s=Solution()
str="abcbba"
print(s.longestSubstr(str))