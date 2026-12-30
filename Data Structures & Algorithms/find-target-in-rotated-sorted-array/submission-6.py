# Time:  O(log n), n = length of nums (two binary searches)
# Space: O(1)
#
# Interview note: PRESENT THIS ONE, good as optimal (redo solved alone on
# 29 Dec 2026). Tidy-up: delete the comments and the unreachable last return,
# and use "target <= nums[-1]" to merge the first two cases.
# Redo once more around 5 Jan 2027.
# Asked at: Google, Microsoft, LinkedIn, Amazon, Uber, Adobe, Apple, NVIDIA,
#   Salesforce, Cohesity
#   | Watch: Meta, Oracle, Palo Alto Networks, Cisco, Flipkart, IBM
# (my assessment, not a guarantee; company tags are user-reported)
class Solution:
    def bin_search(self, arr, target, start,end):
        

        while(start<=end):
            m = (start+end)//2
            if arr[m] == target:
                return m
            elif arr[m] > target:
                end = m -1
            else:
                start = m +1

        return -1

    def search(self, nums: List[int], target: int) -> int:

        # [0,1,2,3,4,5]
        # [3,4,5,6,1,2]

        # m = 2 => 5 => l = 2+1 = 3
        # m = 4 => 1 => r = 4
        n = len(nums)
        l, r = 0, n-1
        while(l<r):

            m = (l+r)//2

            if nums[m]>nums[r]:
                l = m + 1
            else:
                r = m

        if target == nums[n-1]:
            return n-1
        elif target < nums[n-1]:
            return self.bin_search(nums, target, l, n-1)
        else:
            return self.bin_search(nums, target, 0, l-1)
        
        return -1





            
