class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        lm , rm = 0, len(matrix) - 1
        while lm <= rm:
            m = (lm + rm) // 2
            if matrix[m][0] > target:
                rm = m - 1
            elif matrix[m][-1] < target:
                lm = m + 1
            else:
                arr = matrix[m]
                l, r = 0, len(arr) - 1
                while l <= r:
                    m = (l + r) // 2
                    if arr[m] > target:
                        r = m - 1
                    elif arr[m] < target:
                        l = m + 1
                    else:
                        return True
                return False
                    
        return False

        