class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        fast, slow = 0, 0 

        while True:
            fast = nums[nums[fast]]
            slow = nums[slow]

            if fast == slow:
                break
        
        slow2 = 0

        while True:
            if nums[slow] == nums[slow2]:
                return nums[slow]

            slow2 = nums[slow2]
            slow = nums[slow]
            