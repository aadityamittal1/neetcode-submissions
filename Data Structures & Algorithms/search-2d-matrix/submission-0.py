class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rowL = 0
        rowR = len(matrix) - 1

        if target < matrix[0][0] or target > matrix[-1][-1]:
            return False

        while rowL <= rowR:
            rowM = (rowL + rowR) //2
            if target < matrix[rowM][0]:
                rowR = rowM - 1
            elif target >= matrix[rowM][0] and target <= matrix[rowM][-1]:
                colL = 0
                colR = len(matrix[rowM]) - 1
                while colL <= colR:
                    colM = (colL + colR) // 2
                    if target < matrix[rowM][colM]:
                        colR = colM - 1
                    elif target == matrix[rowM][colM]:
                        return True
                    else:
                        colL = colM + 1
                return False
            else:
                rowL = rowM + 1

        return False
