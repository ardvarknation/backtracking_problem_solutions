# Solution for Leetcode problem "Word Search", using recursive DFS
# function and backtracking.

# Description:
# Given an m x n grid of characters board and a string word, return
# true if word exists in the grid.
# The word can be constructed from letters of sequentially adjacent 
# cells, where adjacent cells are horizontally or vertically neighbouring.
# The same letter cell cannot be used more than once.

# Constraints:
#   m == board.length
#   n = board[i].length
#   1 <= m, n <= 6
#   1 <= word.length <= 15
#   board and word consist only of English lowercase and uppercase letters.

# Complexity:
#  - Time: O(m * n * 3^L)  or conservatively O(m * n * 4^L)
#  - Space: O(L)  L is length of word.

def exist(self, board: List[List[str]], word: str) -> bool:

  rows = len(board)
  cols = len(board[0])

  def dfs(r, c, index):
    """
    Returns True if we can match word[index:] starting
    from board[r][c].
    """

    # Base case:
    # If every character in word is matched,
    # the search was successful.
    if index == len(word):
      return True

    # Check for invalid positions:
    # 1. Out of bounds
    # 2. Character doesn't match current letter.
    if (
      r < 0 or r >= rows or
      c < 0 or c >= cols or
      board[r][c] != word[index]
    ):
      return False

    # Mark this cell as visited so it isn't reused.
    temp = board[r][c]
    board[r][c] = "#"

    # Try all four directions for the next character.
    found = (
      dfs(r + 1, c, index + 1) or      # down
      dfs(r - 1, c, index + 1) or      # up
      dfs(r, c + 1, index + 1) or      # right
      dfs(r, c - 1, index + 1)         # left
    )

    # Backtrack:
    # Restore original characters so other paths can 
    # use this cell.
    board[r][c] = temp

    return found

  # Try starting the word from every cell in the grid.
  for r in range(rows):
    for c in range(cols):
      if dfs(r, c, 0):
        return True

  # No valid path.
  return False
