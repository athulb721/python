class Solution():
    def longestRenewalWindow(self,days,k):
        left=0
        length=0
        for right in range(len(days)):
            if days[right]-days[left]>k:
                left+=1
            length=max(length,right-left+1)
        return length
s=Solution()
days=[3,5,7,9]
k=8
print(s.longestRenewalWindow(days,k))