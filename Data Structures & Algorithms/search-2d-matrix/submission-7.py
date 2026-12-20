class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ## can be found together aswell

        ## Only thing is binary search needs to be formatted
        ## properly then afterwards 

        totalRows, totalCols = len(matrix), len(matrix[0])
        
        l, r = 0, (totalRows * totalCols) - 1
        
        while l <= r:
            mid = l + (r - l) // 2
            row, col = mid // totalCols, mid % totalCols

            if matrix[row][col] > target:
                r = mid - 1
            
            elif matrix[row][col] < target:
                l = mid + 1
            
            else:
                return True
        
        return False