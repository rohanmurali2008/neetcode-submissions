class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        i = 0
        j =0
        m = len(matrix)
        n = len(matrix[0])
        while j < n and i <m :
            if (matrix[i][j] == target):
                return True
            if (j+1 < n):
                j +=1
                
            else:
                j= 0
                i +=1
        return False




                
        