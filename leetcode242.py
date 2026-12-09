class Solution(object):
    def isAnagram(self, str1, str2):
        if len(str1)!=len(str2):
            return False
        freq={}
        for char in str1:
            freq[char]=freq.get(char,0)+1
        for char in str2:
            if char not in freq:
                return False
            freq[char]-=1
        return True

str1="listen"
str2="ssssss"
s=Solution()
print(s.isAnagram(str1,str2))