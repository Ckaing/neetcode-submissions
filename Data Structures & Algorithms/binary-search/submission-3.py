class Solution:
    def search(self, nums: List[int], target: int) -> int:
        mid = len(nums) // 2
        cut = 0
        while True:
            if nums == []:
                return -1
            print(nums)
            print(mid)
            if nums[mid] == target:
                return mid+cut
            elif target < nums[mid]:
                nums = nums[0:mid]
                mid = len(nums) // 2
            else:
                nums = nums[mid+1:len(nums)]
                cut+=mid+1
                mid = len(nums) // 2