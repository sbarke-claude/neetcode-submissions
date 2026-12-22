class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # check row wise

        hs = set()

        for i in range(9):
            hs.clear()
            for j in range(9):
                if board[i][j] == ".":
                    continue
                elif board[i][j] not in hs:
                    hs.add(board[i][j])
                else:
                    return False

       # check column wise

        hs.clear()

        for j in range(9):
            hs.clear()
            for i in range(9):
                if board[i][j] == ".":
                    continue
                elif board[i][j] not in hs:
                    hs.add(board[i][j])
                else:
                    return False

        # check 3x3 grid

        for box in range(9):
            hs.clear()
            for i in range(3):
                for j in range(3):
                    row = (box//3) * 3 + i
                    column = (box%3) * 3 + j
                    if board[row][column] == ".":
                        continue
                    elif board[row][column] not in hs:
                        hs.add(board[row][column])
                    else:
                        return False

        return True

        
            
        