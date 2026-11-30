class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        m1={}
        m2={}
        n=len(s)
        m=len(t)
        if m!=n:
            return False
        for i in range(n):
            if s[i] not in m1 and t[i] not in m2:
                m1[s[i]]=t[i]
                m2[t[i]]=s[i]
            elif s[i] in m1 and t[i] in m2:
                if m1[s[i]]!=t[i] or m2[t[i]]!=s[i]:
                    return False
            else:
                return False
        return True
                 

        