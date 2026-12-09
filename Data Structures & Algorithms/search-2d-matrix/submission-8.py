class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        def bst(arr: List[int], target: int) -> bool:
            l, r = 0, len(arr) - 1
            while l <= r:
                mid = (l + r) // 2
                if arr[mid] == target:
                    return True
                elif arr[mid] < target:
                    l = mid + 1   
                else:
                    r = mid - 1  
            return False

        for row in matrix:
            if row[0] <= target and target <= row[-1]:
                return bst(row, target)
        return False