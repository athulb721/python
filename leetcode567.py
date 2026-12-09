class Solution:
    def checkInclusion(self,s1,s2):
        windowcount = len(s1)
        s1_c = counter(s1)
        
        for i in range(n1):
            s1_c[ord(s1[i])-ord('a')]+=1
            windowcount[ord(s2[i])-ord('a')]+=1
            if s1_c == windowcount:
                return True

        for i in range(n1,n2):
                    s1_c[ord(s1[i])-ord('a')]+=1
                    windowcount[ord(s2[i])-ord('a')]+=1
                    if s1_c == windowcount:
                        return True
        return False
s=Solution()
s1 = "ab"
s2 = "eidbaooo"
print(s.checkInclusion(s1,s2))
