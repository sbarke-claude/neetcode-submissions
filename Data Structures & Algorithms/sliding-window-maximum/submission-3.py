# !!! PRACTISE THIS AGAIN - SOLVED WITH STEP-BY-STEP HINTS !!!
# Redo from a blank editor on 2 Jan 2027 and 9 Jan 2027, no hints.
#
# Time:  O(n), n = length of nums (each index is added and removed at most once)
# Space: O(k), the deque holds only indices of the current window (plus O(n - k) output)
#
# Interview note: good to present as optimal. Tidy-up: name dq after what it
# holds, drop the unused blank lines, and import deque in a blank editor.
# Asked at: Google, Microsoft, Amazon, NVIDIA, Adobe, Apple, D. E. Shaw,
#   Salesforce, Uber
#   | Watch: Meta, Oracle, Palo Alto Networks, Cisco, IBM, PhonePe, ServiceNow
# (my assessment, not a guarantee; company tags are user-reported)
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        dq = deque()
        res = []
        n = len(nums)
        for i in range(n):
            if dq and i - dq[0] >= k:
                dq.popleft()

            while dq and nums[i]>=nums[dq[-1]]:
                dq.pop()
            dq.append(i)

            if i>=k-1:
                res.append(nums[dq[0]])

        return res

            

