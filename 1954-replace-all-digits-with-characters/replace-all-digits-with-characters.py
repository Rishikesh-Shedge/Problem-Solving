class Solution:
    def replaceDigits(self, s: str) -> str:
        n=len(s) 
        res=""
        for i in s:
            if i.isalpha():
                res+=i
            else:
                res+=chr((ord(res[-1])-ord("a")+int(i))%26+ord("a"))
        return res