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





            
