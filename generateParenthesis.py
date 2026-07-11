# Solution for LeetCode "Generate Parenthesis" problem.

# Description:
#  Given n pairs of parenthesis, write a function to generate all combinations
#  of well-formed parenthesis.

# Constraint:
# - 1 <= n <= 8

# Complexity:
# - Time: O(Cn * n)  number of solutions is the nth Catalan Number
# - Space: O(n)

def generateParenthesis(self, n: int) -> List[str]:
  # Store all valid combinations
  result = [] 

  def backtrack(current, open_count, close_count):
    """
    @args:
      current: current parenthesis string being built
      open_count: number of '(' used so far
      close_count: number of ')' used so far
    @returns:
      result: list of strings containing constructed parenthesis combinations
    """

    # Base case:
    # If the string length is 2 * n, all parenthesis have been used
    if len(current) == 2 * n:
      result.append(current)
      return

    # Option 1: Add an opening parenthesis
    # Can only be done if all opening parenthesis not used
    if open_count < n:
      backtrack(
        current + '(',
        open_count + 1,
        close_count
      )

    # Option 2: Add a closing parenthesis
    # Can only be done if unmatched opening parenthesis remain
    if close_count < open_count:
      backtrack(
        current + ')',
        open_count,
        close_count + 1
      )


  # Start with an empty string and no parenthesis used
  backtrack("", 0, 0)

  return result
