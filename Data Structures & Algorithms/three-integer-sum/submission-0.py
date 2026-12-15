class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        nums.sort()
        ans = []
        for i in range(len(nums)):

            a = nums[i]

            if i>0 and nums[i]==nums[i-1]:
                continue

            l = i+1
            r = len(nums)-1

            if a>0:
                break

            while l<r:
                
                total = a+nums[l]+nums[r]
                if total==0:
                    
                    ans.append([a,nums[l],nums[r]])
                    l=l+1
                    r=r-1

                    while l<r and nums[l]==nums[l-1]:
                        l=l+1
                       
                    
                    while l<r and nums[r]==nums[r+1]:
                        r=r-1
                        
                
                elif total>0:
                    r=r-1
                
                else:
                    l=l+1
        
        return ans