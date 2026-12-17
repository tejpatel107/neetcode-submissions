class Solution {
    public boolean hasDuplicate(int[] nums) {
        HashMap<Integer, Integer> seen = new HashMap<>();

        for (Integer num : nums) {
            if (seen.getOrDefault(num, 0) > 0) {
                return true;
            }

            seen.put(num, 1);
        }

        return false;
    }
}