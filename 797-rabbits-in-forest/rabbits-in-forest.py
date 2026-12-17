class Solution:
    def numRabbits(self, answers: list[int]) -> int:
        freq={}
        for i in answers:
            freq[i]=freq.get(i,0)+1 
        ans=0
        for i in freq:
            if i==0:
                ans+=freq[i]
            else:
                grp=i+1 
                total=freq[i]
                ans+=((total+grp-1)//grp)*grp
        return ans
