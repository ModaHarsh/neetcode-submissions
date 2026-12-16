class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        ## can be solved with the help of two pointer approach

        l, r = 0, len(numbers) - 1

        while True:
            if numbers[l] + numbers[r] < target:
                l += 1
            elif numbers[l] + numbers[r] > target:
                r -= 1
            else:
                return [l + 1, r + 1]