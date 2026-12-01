class Solution:
    def findCircleNum(self, arr: List[List[int]]) -> int:
        n=len(arr)
        visited=[False]*n
        count=0
        def dfs(i):
            visited[i]=True
            for j in range(n):
                if arr[i][j]==1 and not visited[j]:
                    dfs(j)


        for i in range(n):
            if not visited[i]:
                count+=1
                dfs(i)
        return count

        