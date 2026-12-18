class Solution {
    public List<List<Integer>> threeSum(int[] nums) {

        Arrays.sort(nums); // [-4, -1, -1, 0, 1, 2] , len = 6

        int len = nums.length;
        List<List<Integer>> triplets = new ArrayList<>();

        for (int i = 0; i < len - 2; i++) {

            if (i > 0 && nums[i - 1] == nums[i]) {
                continue;
            }

            int k = i + 1;
            int j = len - 1;

            while (k < j) {
                int total = nums[i] + nums[j] + nums[k];

                if (total == 0) {
                    triplets.add(Arrays.asList(nums[i], nums[j], nums[k]));
                }

                if (total > 0) {
                    j -= 1;
                    continue;
                }

                k += 1;
                while (nums[k] == nums[k-1] && k < j) {
                    k += 1;
                }
            }
        }

        return triplets;
    }
}
