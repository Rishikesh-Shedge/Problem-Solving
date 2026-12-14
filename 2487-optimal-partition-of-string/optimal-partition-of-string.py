class Solution:
    def partitionString(self, s: str) -> int:
        n=len(s) 
        
        seen=set() 
        ct=0
        for i in s:
            if i in seen:
                ct+=1 
                seen=set() 
                seen.add(i) 
            else:
                seen.add(i) 
            
        return ct+1