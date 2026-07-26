# Solution 2 for Leetcode problem "Word Search", using Backtracking,
# which has been optimized to efficiently handle larger words.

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

from collections import Counter
from typing import List

def exist(self, board: List[List[str]], word: str) -> bool:

  rows = len(board)
  cols = len(board[0])

  # -------------------------------------------------------
  # OPTIMIZATION 1:
  # Count all characters on the board and in word.
  #
  # If the word requires more of a character than the board
  # contains, it's impossible to form the word.
  # -------------------------------------------------------
  board_count = Counter(ch for row in board for ch in row)
  word_count = Counter(word)

  for ch in word_count:
    if word_count[ch] > board_count:
      return False

  # ------------------------------------------------------
  # OPTIMIZATION 2:
  # Start searching from the rarer end of the word.
  # 
  # If the word contains multiple 'A's and only one 'B',
  # searching from 'B' drastically reduces number of 
  # starting points.
  # ------------------------------------------------------
  if board_count[word[0]] > board_count[word[-1]]:
    word = word[::-1]

  directions = [
    (1, 0),      # down
    (-1, 0),     # up
    (0, 1),      # right
    (0, -1)      # left
  ]

  def dfs(r: int, c: int, index: int) -> bool:
    """
    Returns True if we can match word[index:] starting
    from board[r][c].
    """

    # Check if position is invalid character is wrong.
    # If so, stop exploring this path.
    if (
      r < 0 or r >= rows or
      c < 0 or c >= cols or
      board[r][c] != word[index]
    ):
      return False

    # If we've matched the final character, the whole
    # word has been found.
    if index == len(word) - 1:
      return True

    # BACKTRACKING STEP:
    # Mark this cell as visited using "#" as this will
    # never be matched with a valid character in word.
    # This prevents same cell being revisited within
    # current search path.
    temp = board[r][c]
    board[r][c] = "#"

    next_char = word[index + 1]

    # ------------------------------------------------
    # OPTIMIZATION 3:
    # Explore all four neighbouring cells.
    # 
    # Only recurse if the neighbour already contains the 
    # next character we are looking for.
    # This avoids unnecessary DFS calls.
    # ------------------------------------------------
    for dr, dc in directions:

      nr = r + dr
      nc = c + dc

      if (
        0 <= nr < rows and
        0 <= nc < cols and
        board[nr][nc] == next_char
      ):

        # Recursive search:
        # If current character matched, try matching next one.
        if dfs(nr, nc, index + 1):

          # Restore before returning to ensure board left unchanged.
          board[r][c] = temp
          return True

  # BACKTRACK:
  # No valid path found from this cell.
  # Undo choice so future searches can use this cell again.
  board[r][c] = temp

  return False

  # -------------------------------------------------------
  # OPTIMIZATION 4:
  # Try every possible starting location.
  #
  # Only start where the first letter exists.
  # -------------------------------------------------------
  for r in range(rows):
    for c in range(cols):

      if board[r][c] == word:
        if dfs(r, c, 0):
          return True

  return False
