# Time:  O(1) on the fixed 9x9 board; O(n^2) for an n x n board
# Space: O(1) on 9x9; O(n) for the single reused set
#
# Interview note: acceptable and optimal in big-O, but it scans the board
# three times with repeated code. Better to present a single pass with sets
# for rows, cols and boxes, box = (r // 3) * 3 + c // 3
# (that uses O(n^2) space, a fair trade-off to mention).
# Asked at: Google, Microsoft, Amazon, Apple, LinkedIn, Uber
#   | Watch: Meta, Oracle
# (my assessment, not a guarantee; company tags are user-reported)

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

        
            
        
