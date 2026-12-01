from collections import deque
class Solution:

    def orangesRotting(self, grid: list[list[int]]) -> int:
        n=len(grid)
        fresh=0
        q=[]
        m=len(grid[0])
        minutes=0
        for i in range(n):
            for j in range(m):
                if grid[i][j]==1:
                    fresh+=1
                elif grid[i][j]==2:
                    q.append((i,j))
        while q and fresh>0:
            for _ in range(len(q)):
                e,f=q.pop(0)
                dir=[(0,1),(1,0),(-1,0),(0,-1)]
                for dx,dy in dir:
                    x=e+dx
                    y=f+dy
                    if (x>=0 and y>=0 and x<n and y<m and grid[x][y]==1):
                        fresh-=1
                        grid[x][y]=2
                        q.append((x,y))
            minutes+=1
        return minutes if fresh<=0 else -1
                
        