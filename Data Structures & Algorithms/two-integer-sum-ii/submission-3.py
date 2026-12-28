class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Similar to original two but slightly different. I need to find indicies that add up to the target
        # I can use two pointers to check the indices of the numbers as I go through the list. If those indices ADD up to the target, return the indices with the smallest first to larger second
        i = 0
        j = len(numbers) - 1
        while i < j:
            if numbers[i] + numbers[j] < target:
                i += 1
            elif numbers[i] + numbers[j] > target:
                j -= 1
            else:
                return [i + 1, j  + 1]