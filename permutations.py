# Solution for LeetCode problem "Permutations", using in-place swapping.

# Description:
#  Given an array nums of distinct integers, return all possible permutations.
#  Can be returned in any order.

# Constraints:
#  - 1 <= nums.length <= 6
#  - -10 <= nums[i] <= 10
#  - All the integers of nums are unique.

# Complexity:
# Time: O(n x n!)
# - There are n! permutations.
# - Copying each permutation takes O(n).
# Space: O(n)
# - Recursion depth is at most n.
# - No additional array is required.

def permute(self, nums: List[int]) -> List[List[int]]:
  # Stores all completed permutations.
  permutations = []

  def backtrack(first):
    """
    first represents the position currently being filled.
    Everything before 'first' is already fixed.
    """

    # Base case:
    # If every position has been filled, we have completed permutation.
    if first == len(nums):
      # Add a copy because nums will continue changing due to future swaps.
      permutations.append(nums[:])
      return

    # Try placing each remaining number in position 'first'.
    for i in range(first, len(nums)):

      # ----- Make a choice ------

      # Swap the current candidate into position 'first'.
      nums[first], nums[i] = nums[i], nums[first]

      # Recursively fill the next position in permutation.
      backtrack(first + 1)

      # ------ Undo the choice (Backtrack) ------

      # Restore the original order for the next iteration.
      nums[first], nums[i] = nums[i], nums[first]

  # Start filling from the first position (index 0).
  backtrack(0)

  return permutations
