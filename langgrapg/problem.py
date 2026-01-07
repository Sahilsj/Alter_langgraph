# Title         : Compute Running Average
# Difficulty    : LOW
# Suggested Time: 15 minutes
#
# Problem Statement:
# Given a list of numbers, return a list where the i-th element is the average of numbers up to index i (inclusive).
#
# Input / Output:
# Input: list nums (ints or floats). Output: list of floats.
#
# Constraints / Notes:
# O(n) time. Avoid recomputing sums for each prefix.
#
# Examples:
# [2,4,6] -> [2.0,3.0,4.0]
# [1] -> [1.0]
#
# Candidate Instructions:
# Implement running_average(nums: list[float]) -> list[float].

def avger_num(nums):
    list2 = []
    ag_sum = 0.0
    
    for i in range(len(nums)):
        ag_sum += nums[i]
        avg = ag_sum/(i+1)
        list2.append(avg)
    
    return list2
## output
nums = [2,4,6,12]
print(avger_num(nums))

