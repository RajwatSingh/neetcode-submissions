class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        box = [[set() for _ in range(3)] for _ in range(3)]

        for i in range(len(board)):
            row = set()
            col = set()

            for r in board[i]:
                if r == '.':
                    continue

                if r in row:
                    return False

                row.add(r)

            for c in board:
                if c[i] == '.':
                    continue

                if c[i] in col:
                    return False
                
                col.add(c[i])

            for index in range(len(board)):
                s = box[i // 3][index // 3]

                if board[i][index] == '.':
                    continue

                if board[i][index] in s:
                    return False
                
                s.add(board[i][index])


        return True

            


        