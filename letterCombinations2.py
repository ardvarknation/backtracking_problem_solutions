# Solution to the LeetCode problem "Letter Combinations of a Phone Number" using iteration (Queue/BFS).

# Description:
#  Given a string containing the letters 2-9 inclusive, return all possible letter combinations
#  that the number could represent from a phone dialing pad. Return answer in any order.

# Constraints:
# - 1 <= digits.length <= 4
# - digits[i] is a digit in the range ['2', '9']

# Complexity:
# - Time: O(n^4)
# - Space: O(n)

def letterCombinations(self, digits: str) -> List[str]:
  """
  Return all possible letter combinations for a phone number.

  @args: digits (str) - String containing digits 2-9
  @returns: combinations (List) - All possible letter combinations
  """

  # Edge case: if input empty
  if not digits:
    return []

  # Phone keypad mapping
  phone_map = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs",
    "8": "tuv",
    "9": "wxyz"
  }

  combinations = [""]

  for digit in digits:
    new_combinations = []

    for combo in combinations:
      for letter in phone_map:
        new_combinations.append(combo + letter)

    combinations = new_combinations

  return combinations
  
