class Solution:
    def findLonely(self, nums: list[int]) -> list[int]:
        n=len(nums) 
        lst=[]
        sen=set()
        seen=set()
        for i in range(n):
            if nums[i] in sen:
                seen.add(nums[i]) 
            sen.add(nums[i])
        for i in range(n):
            seen.add(nums[i]+1)
            seen.add(nums[i]-1)
        for i in range(n):
            if nums[i] not in seen:
                lst.append(nums[i]) 
        return lst

        