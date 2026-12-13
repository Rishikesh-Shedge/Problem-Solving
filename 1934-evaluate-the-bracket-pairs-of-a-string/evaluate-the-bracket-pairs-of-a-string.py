class Solution:
    def evaluate(self, s: str, knowledge: list[list[str]]) -> str:
        mp={} 
        for key,value in knowledge:
            mp[key]=value 
        
        key="" 
        res="" 
        inside = False 
        for ch in s:
            if ch=="(":
                key=""
                inside=True 

            elif ch==")":
                res+=mp.get(key,"?")
                inside=False 

            elif inside:
                key+=ch 
            else:
                res+=ch 
        return res
            