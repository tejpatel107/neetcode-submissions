class Solution {
    public int longestConsecutive(int[] nums) {

        HashSet<Integer> set = new HashSet<>();

        for (int num : nums) {
            set.add(num);
        }

        int maxLen = 0;

        for (int num : nums) {
            
            if (set.contains(num-1)) {
                continue;
            }

            maxLen = Math.max(maxLen, 1 + countNext(num+1,set));
        }

        return maxLen;

    }

    public int countNext(int num, HashSet<Integer> set) {
        int len = 0;
        while (set.contains(num)) {
            len += 1;
            num += 1;
        }
        return len;
    }
}
