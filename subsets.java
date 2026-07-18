import java.util.ArrayList;
import java.util.List;

public class Subsets {

  public List<List<Integer>> subsets(int[] nums) {
    List<List<Integer>> result = new ArrayList<>();
    backtrack(nums, 0, new ArrayList<>(), result);
    return result
  }

  private void backtrack(int[] nums, int start,
                        List<Integer> currentSubset,
                        List<List<Integer>> result) {

    // Add a copy of current subset
    result.add(new ArrayList<>(currentSubset));

    for (int i = start; i < nums.length; i++) {

      // Choose
      currentSubset.add(nums[i]);

      // Explore
      backtrack(nums, i + 1, currentSubset, result);

      // Unchoose (backtrack)
      currentSubset.remove(currentSubset.size() - 1);

    }
  }

  // Call function:
  public static void main(String[] args) {
    Subsets solution = new Subsets();

    int[] nums = {1, 2, 3}
    List<List<Integer>> result = solution.Subsets(nums);
    System.out.println(result);
  }
}
