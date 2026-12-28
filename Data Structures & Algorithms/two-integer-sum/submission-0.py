# Time:  O(n), n = len(nums)
# Space: O(n), the hash map holds up to n entries
#
# Interview note: good to present as optimal. One pass: store the partner each number needs (target - x), so a match appears as soon as the second number arrives.
# Asked at: Google, Microsoft, LinkedIn, Amazon, Apple, NVIDIA, Atlassian, Adobe, Salesforce, Uber, D. E. Shaw | Watch: Meta, Oracle, IBM, Intuit, Airbnb, Palo Alto Networks, ServiceNow, Flipkart, PhonePe, Snowflake, Cisco, Mastercard, DevRev, Deutsche Bank
# (my assessment, not a guarantee; company tags are user-reported)
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hm = {}

        for i in range(len(nums)):

            if (nums[i] in hm):
                return [hm[nums[i]], i]
                
            req = target - nums[i]

            hm[req] = i

            
        