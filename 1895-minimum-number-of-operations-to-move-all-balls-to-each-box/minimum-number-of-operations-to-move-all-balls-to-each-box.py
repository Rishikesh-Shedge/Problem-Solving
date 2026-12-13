class Solution:
    def minOperations(self, boxes: str) -> list[int]:
        n=len(boxes) 
        lst=[0]*n
        for i in range(n):
            suum=0
            for j in range(n):
                if boxes[j]=="1":
                    suum+=abs(i-j) 
            lst[i]=suum
        return lst

