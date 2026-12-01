class Solution:
    def solve(self,image,i,j,color,co):
        n=len(image)
        m=len(image[0])
        if(i<0 or i>=n or j<0 or j>=m or image[i][j]!=co):
            return
        image[i][j]=color
        self.solve(image,i+1,j,color,co)
        self.solve(image,i,j+1,color,co)
        self.solve(image,i-1,j,color,co)
        self.solve(image,i,j-1,color,co)
        
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        n=len(image)
        co=image[sr][sc]
        if co==color:
            return image
        self.solve(image,sr,sc,color,co)
        return image
        