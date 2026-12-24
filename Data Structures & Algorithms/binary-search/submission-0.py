class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low = 0
        length = len(nums) - 1
        high = length
        while low <= high:
            mid = low + (high - low) // 2

            if target < nums[mid]:
                high = mid - 1

            elif target > nums[mid]:
                low = mid + 1
            
            else:
                return mid

        return -1


        