class Solution:
    def removeDuplicates(self, s: str) -> str:
        n=len(s)
        stack=[] 
        
        for i in range(n):
            if stack and s[i]==stack[-1]:
                stack.pop() 
            else:
                stack.append(s[i])
        return "".join(map(str,stack))
        