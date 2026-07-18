# Solution using Python 3 for LeetCode problem "Subsets" using backtracking.

# Description:
#   Given an integer array, nums, of unique elements, return all possible subsets (the power set).
#   The solution must not contain any duplicate subsets. Return the solution in any order. 

# Constraints:
#  - 1 <= nums.length <= 10
#  - -10 <= nums[i] <= 10
#  - All the numbers of nums are unique.

# Complexity Analysis:
# Time: O(n x 2^n)
#  - There are 2^n subsets.
#  - Copying each subset can take up to O(n).
# Space: O(n)

def subsets(self, nums: List[int]) -> List[List[int]]:
  result = []

  def backtrack(start, current_subset):
    # Add current subset to results
    result.append(current_subset[:])

    for i in range(start, len(nums)):
      # Choose next number
      current_subset.append(nums[i])

      # Explore remaining numbers
      backtrack(i + 1, current_subset)

      # Unchoose (backtrack)
      current_subset.pop()

  backtrack(0, [])

  return result
