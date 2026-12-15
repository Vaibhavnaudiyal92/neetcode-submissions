class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        ans = []

        i = 0
        j = len(numbers)-1

        while i<j:
            total = numbers[i]+numbers[j]

            if total==target:
                ans.append(i+1)
                ans.append(j+1)
                break
            
            elif total>target:
                j=j-1
            
            else:
                i=i+1

        
        return ans