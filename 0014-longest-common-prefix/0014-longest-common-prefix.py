class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        strs.sort()
        one=strs[0]
        two=strs[-1]
        ans=""
        for i in range(min(len(one),len(two))):
            if one[i]==two[i]:
                ans+=one[i]
            else:
                break
        return ans

        