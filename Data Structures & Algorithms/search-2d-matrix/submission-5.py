class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        if len(matrix) == 1:
            if target in matrix[0]:
                return True
            return False
        
        ROWS, COLS = len(matrix), len(matrix[0])
        top = 0
        bottom = ROWS - 1
        targetRow = 0
        while top <= bottom:

            mid = (top + bottom) // 2

            if target < matrix[mid][0]:
                bottom = mid - 1
            elif target > matrix[mid][-1]:
                top = mid + 1
            else:
                targetRow = mid
                break
        
        l = 0
        r = COLS - 1
        while l <= r:

            m = (l + r) // 2

            if target > matrix[targetRow][m]:
                l = m + 1
            elif target < matrix[targetRow][m]:
                r = m - 1
            else:
                return True

        return False
        