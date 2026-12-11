class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        front = 0
        back = len(numbers) - 1
        while front <= back:
            addedNums = numbers[front] + numbers[back]
            if addedNums == target:
                return [front+1,back+1]
            elif target > addedNums:
                front+=1
            else:
                back-=1
        
        return [front+1,back+1]