class Solution {
    public int maxArea(int[] heights) {
        
        int maxVol = 0;
        int i = 0, j = heights.length - 1;

        while (i < j) {
            
            maxVol = Math.max(maxVol, (j-i) * Math.min(heights[i],heights[j]));

            if (heights[i] > heights[j]) {
                j -= 1;
            } else {
                i += 1;
            }
        }

        return maxVol;
    }
}
