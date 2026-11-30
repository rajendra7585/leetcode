class Solution:
    def longestPalindrome(self, s: str) -> str:
        n=len(s)
        maxi=""
        for k in range(n):
            i=k
            j=k
            while(i>=0 and j<n):
                if s[i]==s[j]:
                    i-=1
                    j+=1
                    if i<0 or j>=n:
                        if j-i-1>len(maxi):
                            maxi=s[i+1:j]
                else:
                    if j-i-1>len(maxi):
                        maxi=s[i+1:j]
                    break
        for k in range(n):
            i=k
            j=k+1
            while(i>=0 and j<n):
                if s[i]==s[j]:
                    i-=1
                    j+=1
                    if i<0 or j>=n:
                        if j-i-1>len(maxi):
                            maxi=s[i+1:j]
                else:
                    if j-i-1>len(maxi):
                        maxi=s[i+1:j]
                    break
        return maxi

                    
        