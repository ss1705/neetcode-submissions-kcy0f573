class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            seen = set()
            for num in row:
                if num == ".":
                    continue
                
                elif num in seen:
                    return False

                else:
                    seen.add(num)

        for i in range(9):
            seen = set()
            for j in range(9):     
                if board[j][i] == ".":
                    continue

                elif board[j][i] in seen:
                    return False

                else:
                    seen.add(board[j][i])

        for i in range(0, 7, 3):
            for j in range(0, 7, 3):
                seen = set()
                for row in range(i, i+3):
                    for col in range(j, j+3):
                        if board[row][col] == ".":
                            continue
                        elif board[row][col] in seen:
                            return False
                        else:
                            seen.add(board[row][col])

        return True
                
                