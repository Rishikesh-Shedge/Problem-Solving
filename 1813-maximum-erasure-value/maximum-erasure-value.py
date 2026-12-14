class Solution:
    def maximumUniqueSubarray(self, nums: list[int]) -> int:
        seen=set()
        n=len(nums) 
        ksum=0
        prefix=[0]*(n+1)
        for i in range(n):
            ksum+=nums[i] 
            prefix[i+1]=ksum
        suum=0
        left=0
        ans=0
        for right in range(n):
            while nums[right] in seen:
                seen.remove(nums[left]) 
                left+=1 
            seen.add(nums[right])
            ans=max(ans,prefix[right+1]-prefix[left])
        return ans
