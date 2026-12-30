class Solution:
    def lowerBound(self,nums,target):  #lower bound for finding first index
        n=len(nums)
        lb =-1
        low = 0
        high = n-1
        while low<=high:
            mid = (low+high)//2
            if nums[mid]>=target:
                lb = mid
                high = mid-1
            else:
                low = mid+1
        return lb

    def upperBound(self,nums,target):  #upper bound-1 for finding last index
        n=len(nums)
        ub=n
        low = 0
        high = n-1
        while low<=high:
            mid = (low+high)//2
            if nums[mid] > target:
                ub = mid
                high = mid-1
            else:
                low = mid+1
        return ub
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        #Using Binary Search bcoz of TC of log(n)
        
        lb = self.lowerBound(nums,target)
        if lb == -1 or nums[lb] != target:
            return [-1,-1]
        ub = self.upperBound(nums,target)
        return[lb,ub-1]