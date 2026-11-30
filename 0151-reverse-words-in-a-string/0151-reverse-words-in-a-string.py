class Solution:
    def reverseWords(self, s: str) -> str:
        ans=s.split()
        ans.reverse()
        a=" ".join(ans)
        return a
        