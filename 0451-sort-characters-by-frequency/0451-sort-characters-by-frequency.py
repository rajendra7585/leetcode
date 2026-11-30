class Solution:
    def frequencySort(self, s: str) -> str:
        m={}
        ans=""
        for i in s:
            m[i]=m.get(i,0)+1

        d=sorted(m.items(),key=lambda x:x[1],reverse=True)
        for k,v in d:
            ans+=(k*v)
        return ans




        