# Time:  O(n), n = len(nums)
# Space: O(n), the hash map holds up to n entries
#
# Interview note: PRESENT THIS ONE over submission-0: look up the partner
# (target - x) first, then store the number itself. It is the easier one to explain.
# Asked at: Google, Microsoft, LinkedIn, Amazon, Apple, NVIDIA, Atlassian, Adobe, Salesforce, Uber, D. E. Shaw | Watch: Meta, Oracle, IBM, Intuit, Airbnb, Palo Alto Networks, ServiceNow, Flipkart, PhonePe, Snowflake, Cisco, Mastercard, DevRev, Deutsche Bank
# (my assessment, not a guarantee; company tags are user-reported)
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hm = {}

        for i in range(len(nums)):
            diff = target-nums[i]
            if diff in hm:
                return [hm[diff], i]
            else:
                hm[nums[i]] = i

            
        