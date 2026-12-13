class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n=len(nums) 
        ct=0
        for i in range(n-2):
            if nums[i]==0:
                nums[i]=1
                ct+=1
                if nums[i+1]==1:
                    nums[i+1]=0 
                elif nums[i+1]==0:
                    nums[i+1]=1 
                if nums[i+2]==1:
                    nums[i+2]=0 
                elif nums[i+2]==0:
                    nums[i+2]=1 
        if nums.count(1)==n:
            return ct
        return -1                

