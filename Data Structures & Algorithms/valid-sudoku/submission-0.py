class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # row validity
        for i in range(0, 9):
            seen = []
            for j in range(0, 9):
                if board[i][j] != ".":
                    if board[i][j] not in seen:
                        seen.append(board[i][j])
                    else:
                        return False

        # column validity
        for j in range(0, 9):
            seen = []
            for i in range(0, 9):
                if board[i][j] != ".":
                    if board[i][j] not in seen:
                        seen.append(board[i][j])
                    else:
                        return False
        
        # box validity
        ind = [0, 3, 6]
        for b in ind:
            for a in ind:
                seen = []
                for i in range(0 + a, 3 + a):
                    for j in range(0 + b, 3 + b):
                        if board[i][j] != ".":
                            if board[i][j] not in seen:
                                seen.append(board[i][j])
                            else:
                                return False
        
        return True
