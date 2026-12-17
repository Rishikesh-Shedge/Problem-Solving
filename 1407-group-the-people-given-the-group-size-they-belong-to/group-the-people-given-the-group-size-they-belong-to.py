class Solution:
    def groupThePeople(self, nums: list[int]) -> list[list[int]]:
        n=len(nums) 
        freq={}
        ans=[] 
        for i in range(n):
            if nums[i] not in freq:
                freq[nums[i]]=[] 
            freq[nums[i]].append(i) 
            if len(freq[nums[i]])==nums[i]:
                ans.append(freq[nums[i]]) 
                freq[nums[i]]=[] 
        return ans