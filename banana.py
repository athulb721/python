class Solution():
    def addBanana(self,bunch,hour):
        low=1
        high=max(bunch)
        while low<high:
            mid=low+(high-low)//2
            hours=0
            for i in bunch:
                hours+=(i+mid-1)//mid

            if hours<=hour:
                high=mid
            else:
                low=mid+1
        return low
s=Solution()
bunch=[3,6,7,11]
hour=8
print(s.addBanana(bunch,hour))



