class Solution:
    def findDifferentBinaryString(self, nums: list[str]) -> str:
        n=len(nums) 
        lst=[]
        for i in range(2**n):
            lst.append(format(i, f'0{n}b'))
        for num in lst:
            if num not in nums:
                return num 
                break 