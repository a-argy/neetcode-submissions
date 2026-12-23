class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # redoing after I needed assistance yesterday
        # we're using the 2 pointers approach, with a second and third (like 2sum)
        # trouble comes when we need to prevent duplicates. In order to prevent
        # that, we need to to continue searching even if a sum of 0 is found,
        # by narrowing the window one further on both sides and on top of that,
        # we can't let the first two values repeat, because it takes 2 for a 
        # unique solution
        result = []
        nums.sort()
        print(nums)

        for first, num in enumerate(nums):
            if first != 0 and num == nums[first - 1]:
                continue
            second = first + 1
            third = len(nums) - 1
            while second < third:
                if num + nums[second] + nums[third] == 0:
                    result.append([num, nums[second], nums[third]])
                    second += 1
                    third -= 1
                    while (second < third) and nums[second] == nums[second - 1]:
                        second += 1

                elif num + nums[second] + nums[third] < 0:
                    second += 1

                elif num + nums[second] + nums[third] > 0:
                    third -= 1
        
        return result







        

        