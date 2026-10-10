class Solution:
    # check if dupe exists. each column is 0,3,6 or  1,4,7 or 2,5,8. each row is defined as 0,1,2 3,4,5,  6,7,8
    def isDuplicate(self, row: List[str]) -> bool:
        exists = []

        for i in range(len(row)):
            if row[i] == ".":
                continue

            if row[i] in exists:
                return True
            else:
                exists.append(row[i])

        return False

    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # Check rows
        for row in range(9):
            if self.isDuplicate(board[row]):
                return False

        # Check columns
        for col in range(9):
            curr_col = []

            for row in range(9):
                curr_col.append(board[row][col])

            if self.isDuplicate(curr_col):
                return False

        # Check 3x3 boxes
        for row_start in range(0, 9, 3):
            for col_start in range(0, 9, 3):
                threeby = []

                for row in range(row_start, row_start + 3):
                    for col in range(col_start, col_start + 3):
                        threeby.append(board[row][col])

                if self.isDuplicate(threeby):
                    return False

        return True




 
        