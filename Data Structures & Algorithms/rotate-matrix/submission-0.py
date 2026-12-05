class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        ## reversing the matrix vertically

        n = len(matrix)
        if n % 2 == 0:
            m = int(n / 2)
        else:
            m = int((n + 1)/2)


        for i in range(m):      ## selecting rows
            for j in range(n):      ## selecting cols
                temp = matrix[i][j]
                matrix[i][j] = matrix[n - i - 1][j]
                matrix[n - i - 1][j] = temp
        
        ## transposing the reversed matrix
        for i in range(n):
            for j in range(i + 1):
                temp2 = matrix[i][j]
                matrix[i][j] = matrix[j][i]
                matrix[j][i] = temp2