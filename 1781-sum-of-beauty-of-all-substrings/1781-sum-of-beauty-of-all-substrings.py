class Solution:
    def beautySum(self, s: str) -> int:
        n=len(s)
        
        ans=0
        for i in range(n):
            m={}
            for j in range(i,n):
                m[s[j]]=m.get(s[j],0)+1
                r=float('inf')
                l=float('-inf')
                for p,q in m.items():
                    
                    r=min(r,q)
                    l=max(l,q)
                ans+=(l-r)
        return ans

            
            

        