class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        ct=1
        ans=[]
        stack=[]
        for i in word:
            stack.append(i)
            if i==ch: 
                while len(stack)!=0 and ct>0:
                    x=stack.pop() 
                    ans.append(x)
                ct-=1
        return "".join(map(str,ans+stack))


        
            

