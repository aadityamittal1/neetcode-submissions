class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for i in range(9)]
        cols = [set() for i in range(9)]
        squares = [set() for i in range(9)]

        for r in range(9):
            for c in range(9):
                item = board[r][c]
                if item == '.':
                    continue
                s = (r // 3) * 3 + (c // 3)
                if item in rows[r] or item in cols[c] or item in squares[s]:
                    return False
                rows[r].add(item)
                cols[c].add(item)
                squares[s].add(item)
        return True
