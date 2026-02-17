from typing import List

class Solution:
    def threeSumClosest(nums: List[int], target: int) -> int:
        nums.sort()

        i=0
        j=len(nums)-1
        closest = 10**4+1
        current_sum = 0

        while i!=j-1:
            for x in range(i+1,j):
                temp_sum = nums[x]+nums[i]+nums[j]
                if abs(temp_sum-target)<closest: 
                    current_sum = temp_sum
                    closest = abs(temp_sum-target)
            if current_sum<=0: i+=1
            else: j-=1

        return current_sum
    
    
nums =[10,20,30,40,50,60,70,80,90]

print(Solution.threeSumClosest(nums, 1))