class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        n=len(s)
        ans=""
        cnt=0
        for i in range(n):
            if s[i]=='(':
                if cnt>0:
                    ans+="("
                cnt+=1
            elif s[i]==')':
                cnt-=1
                if cnt>0:
                    ans+=")"
                
        return ans

        