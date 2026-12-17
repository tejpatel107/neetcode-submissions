class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        ROWS = len(matrix)
        COLS = len(matrix[0])

        l = 0
        h = ROWS - 1
        mid = -1
        
        while l <= h:

            m = l + (h - l) // 2

            if target < matrix[m][0]:
                h = m - 1
            elif target > matrix[m][-1]:
                l = m + 1
            else:
                mid = m
                break
        
        if l > h:
            return False

        left = 0
        right = COLS - 1

        while left <= right:

            mid = (left + right) // 2

            if target < matrix[m][mid]:
                right = mid - 1
            elif target > matrix[m][mid]:
                left = mid + 1
            else:
                return True

        return False 
