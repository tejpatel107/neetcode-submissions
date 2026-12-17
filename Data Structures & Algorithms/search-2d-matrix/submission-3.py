class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        if len(matrix) == 1:
            if target in matrix[0]:
                return True
            return False
        
        top = 0
        bottom = len(matrix) - 1

        while top <= bottom:

            mid = (top + bottom) // 2

            if target in matrix[mid]:
                return True
            elif target < matrix[mid][0]:
                bottom = mid - 1
            else:
                top = mid + 1

        return False
        