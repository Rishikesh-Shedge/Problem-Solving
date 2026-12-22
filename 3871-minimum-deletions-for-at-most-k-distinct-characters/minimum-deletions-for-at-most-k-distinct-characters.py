class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq={} 
        for i in s:
            freq[i]=freq.get(i,0)+1
        suum=0
        res=sorted(freq.items(),key=lambda x:x[1],reverse=True) 
        
        for i in range(len(res)):
            if len(res)<=k:
                break 
            x=res.pop() 
            suum+=x[1] 
        return suum