class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq={} 
        lst=[]
        for i in bulbs:
            freq[i] = freq.get(i,0)+1 
        for i in freq:
            if freq[i]%2!=0:
                lst.append(i) 
        return sorted(lst)