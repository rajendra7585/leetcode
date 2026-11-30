class Solution:
    def frequencySort(self, s: str) -> str:
        m={}
        ans=""
        for i in s:
            m[i]=m.get(i,0)+1
        d=dict(sorted(m.items(),key=lambda x:x[1],reverse=True))
        for x,y in d.items():
            ans+=(x*y)
        return ans



        