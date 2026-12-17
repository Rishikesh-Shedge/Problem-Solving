class Solution:
    def groupThePeople(self, groupSizes: list[int]) -> list[list[int]]:
        n=len(groupSizes) 
        freq={}
        for key,val in enumerate(groupSizes):
            if val not in freq:
                freq[val]=[] 
            freq[val].append(key)
        
        ans=[] 
        for i in freq:
            temp=[] 
            for j in freq[i]:
                temp.append(j)
                
                if len(temp)==i:
                    ans.append(temp)
                    temp=[]
        return ans