class Solution:
    def getDescentPeriods(self, nums: list[int]) -> int:
        n=len(nums) 
        ans=1
        ct=0 
        for i in range(n):
            if i>0 and nums[i-1]-nums[i]==1:
                ans+=1
            else:
                ans=1
            ct+=ans
        return ct

