class Solution:
    def minimumSteps(self, s: str) -> int:
        n=len(s) 
        ct=0 
        ans=0 
        for i in range(n):
            if s[i]=="1":
                ct+=1 
            else:
                ans+=ct 
        return ans