class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort() 
        s.sort() 
        i=j=0 
        n=len(g) 
        m=len(s)
        ct=0
        while i<n and j<m:
            if s[j]>=g[i]:
                ct+=1 
                i+=1 
            j+=1 
                
        return ct