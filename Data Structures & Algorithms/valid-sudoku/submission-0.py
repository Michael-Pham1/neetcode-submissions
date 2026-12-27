class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def validRow(row):
            exists = set()
            for i in range(9):
                cell = board[row][i]
                if cell == ".":
                    continue
                if cell not in exists:
                    exists.add(board[row][i])
                else:
                    return False
            return True

        def validColumn(column):
            exists = set()
            for i in range(9):
                cell = board[i][column]
                if cell == ".":
                    continue
                if cell not in exists:
                    exists.add(board[i][column])
                else:
                    return False
            return True

        def validBox(box):
            col = (box % 3) * 3
            row = (box // 3) * 3
            exists = set()
            for i in range(3):
                for j in range(3):
                    cell = board[row + i][col + j]
                    if cell == ".":
                        continue
                    if cell not in exists:
                        exists.add(cell)
                    else:
                        return False
            return True
                    
        for i in range(9):
            if not validRow(i):
                return False
            if not validColumn(i):
                return False
            if not validBox(i):
                return False
        return True