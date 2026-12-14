class Solution:
    def findLeastNumOfUniqueInts(self, arr: List[int], k: int) -> int:
        freq={} 
        for i in arr:
            freq[i]=freq.get(i,0)+1 
        print(freq)
        lst=[]
        for i in freq:
            lst.append(freq[i])
        lst.sort() 
        for i in range(len(lst)):
            x=k-lst[i] 
            if x>=0:
                k=x
                lst[i]=0 
            else:
                lst[i]=lst[i]-k 
                break 
        return len(lst)-lst.count(0)