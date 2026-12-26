# Time:  O(log n), n = length of nums (two binary searches)
# Space: O(1)
#
# Interview note: PRESENT THIS ONE, good as optimal. Tidy-up: delete the
# commented-out lines and pass start - 1 as the left half's hi.
# NEEDS PRACTICE: solved with hints on the pivot inequalities.
# Redo from a blank editor around 29 Dec 2026 and 5 Jan 2027 (see TRICKS.md).
# Asked at: Google, Microsoft, LinkedIn, Amazon, Uber, Adobe, Apple, NVIDIA,
#   Salesforce, Cohesity
#   | Watch: Meta, Oracle, Palo Alto Networks, Cisco, Flipkart, IBM
# (my assessment, not a guarantee; company tags are user-reported)

class Solution:

    def bin_search(self, arr, target, lo, hi):

        while(lo<=hi):
            m = (lo+hi)//2

            if arr[m]==target:
                return m
            elif arr[m]<target:
                lo = m + 1
            else:
                hi = m-1

        return -1


    def search(self, nums: List[int], target: int) -> int:
        
        # find pivot
        n = len(nums)
        start = 0
        end = n - 1

        while(start<end):
            mid = (start+end)//2

            if nums[mid]<=nums[end]:
                end = mid
            else:
                start = mid + 1

        # bin_search on both parts
        # p1 = self.bin_search(nums, target, 0, start)
        # p2 = self.bin_search(nums, target, start, n-1)

        if target<=nums[-1]:
            return self.bin_search(nums, target, start, n-1)
        else:
            return self.bin_search(nums, target, 0, start)