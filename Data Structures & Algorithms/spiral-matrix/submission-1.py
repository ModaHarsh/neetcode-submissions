class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:


        directions = [[0, 1], [1, 0], [0, -1], [-1, 0]]
        visit = set()

        m = len(matrix)
        n = len(matrix[0])
        res = []


        def dfs(row, col, direction):
            
            if (row < 0) or (row >= m) or (col < 0) or (col >= n) or (row, col) in visit:
                row = row - direction[0]
                col = col - direction[1]
                newDirection = (directions.index(direction) + 1)
                if newDirection == 4:
                    newDirection = 0
                dr, dc = directions[newDirection][0], directions[newDirection][1]
                dfs(row + dr, col + dc, [dr, dc])
                return 


            res.append(matrix[row][col])
            visit.add((row, col))
            if len(res) == (m * n):
                return 
            dfs(row + direction[0], col + direction[1], direction)
    
        dfs(0, 0, [0, 1])
        return res
