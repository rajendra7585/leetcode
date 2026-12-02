class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        st=[]
        ans=0
        n=len(heights)
        for i in range(n+1):
            curr=heights[i] if i<n else 0
            while st and heights[st[-1]]>curr:
                h=heights[st.pop()]
                if not st:
                    w=i
                else:
                    w=i-st[-1]-1
                ans=max(ans,h*w)
            st.append(i)
        return ans
        