class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        totalRows = len(matrix)
        totalCols = len(matrix[0])
        

        l, r = 0, len(matrix) - 1
        

        row = 0
        while l <= r:
            mid = (l + r) // 2
            if matrix[mid][0] > target:
                r = mid - 1
            elif matrix[mid][totalCols - 1] < target:
                l = mid + 1
            else:
                row = mid
                break
        

        l, r = 0, len(matrix[0]) - 1
        while l <= r:
            mid = (l + r) // 2
            if matrix[row][mid] > target:
                r = mid - 1
            elif matrix[row][mid] < target:
                l = mid + 1
            else:
                return True
        
        return False