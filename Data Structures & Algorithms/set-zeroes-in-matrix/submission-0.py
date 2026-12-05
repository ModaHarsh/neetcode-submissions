class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        ## can be solved with O(1) space aswell

        totalRows = len(matrix)
        totalCols = len(matrix[0])

        def hasher(row, col):       ## (p, q)
            for i in range(totalRows):
                if matrix[i][col] == 0:
                    continue
                else:
                    matrix[i][col] = "#"
            
            for j in range(totalCols):
                if matrix[row][j] == 0:
                    continue
                else:
                    matrix[row][j] = "#"

        for i in range(totalRows):
            for j in range(totalCols):
                if matrix[i][j] == 0:
                    hasher(i, j)        ## changes all non zero elements to #

        for i in range(totalRows):
            for j in range(totalCols):
                if matrix[i][j] == "#":
                    matrix[i][j] = 0
