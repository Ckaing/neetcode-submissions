class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        nums = {1, 2, 3, 4, 5, 6, 7, 8, 9}
        rows = {i: nums.copy() for i in range(1, 10)}
        cols = {i: nums.copy() for i in range(1, 10)}
        quad = {i: nums.copy() for i in range(1, 10)}
        rowCount = 1
        for row in board:
            colCount = 1
            for item in row:
                if item != ".":
                    if int(item) in rows[rowCount]:
                        rows[rowCount].remove(int(item))
                    else:
                        return False
                    if int(item) in cols[colCount]:
                        cols[colCount].remove(int(item))
                    else:
                        return False

                    if 0 < rowCount and rowCount < 4:
                        if 0 < colCount and colCount < 4:
                            if int(item) in quad[1]:
                                quad[1].remove(int(item))
                            else:
                                return False
                        elif 3 < colCount and colCount < 7:
                            if int(item) in quad[2]:
                                quad[2].remove(int(item))
                            else:
                                return False
                        elif 6 < colCount and colCount < 10:
                            if int(item) in quad[3]:
                                quad[3].remove(int(item))
                            else:
                                return False
                    elif 3 < rowCount and rowCount < 7:
                        if 0 < colCount and colCount < 4:
                            if int(item) in quad[4]:
                                quad[4].remove(int(item))
                            else:
                                return False
                        elif 3 < colCount and colCount < 7:
                            if int(item) in quad[5]:
                                quad[5].remove(int(item))
                            else:
                                return False
                        elif 6 < colCount and colCount < 10:
                            if int(item) in quad[6]:
                                quad[6].remove(int(item))
                            else:
                                return False
                    elif 6 < rowCount and rowCount < 10:
                        if 0 < colCount and colCount < 4:
                            if int(item) in quad[7]:
                                quad[7].remove(int(item))
                            else:
                                return False
                        elif 3 < colCount and colCount < 7:
                            if int(item) in quad[8]:
                                quad[8].remove(int(item))
                            else:
                                return False
                        elif 6 < colCount and colCount < 10:
                            if int(item) in quad[9]:
                                quad[9].remove(int(item))
                            else:
                                return False
                colCount+=1
            rowCount+=1
        return True




