class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ## sort the array
        ## put l and r in the boundries
        ## for every i in between
        ## move l and r till l<i<r
        ## and if a valid triplet is found append it to our result


        nums.sort()
        res = []
        for i in range(len(nums) - 2):
            l, r = i + 1, len(nums) - 1
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            while l<r:
                s = nums[l] + nums[i] + nums[r]
                if s < 0:
                    l += 1
                elif s > 0:
                    r -= 1
                else:
                    triplet = [nums[i], nums[l], nums[r]]
                    res.append(triplet)
                    while l < r and nums[l] == nums[l + 1]:
                        l += 1
                    while l < r and nums[r] == nums[r - 1]:
                        r -= 1
                    l += 1
                    r -= 1
        return res
