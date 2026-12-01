class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        n,m=len(matrix),len(matrix[0])
        low,high=0,n*m-1
        while low<=high:
            mid=(low+high)//2
            row,col=mid//m,mid%m
            if matrix[row][col]==target:
                return True
            elif matrix[row][col]<target:
                low=mid+1
            else:
                high=mid-1
        return False
            
        