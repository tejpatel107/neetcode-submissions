class Solution {
    public int maxProfit(int[] prices) {
        
        int min = Integer.MAX_VALUE;
        int profit = 0;

        for (int i = 0; i < prices.length; i++){

            if (prices[i] < min){
                min = prices[i];

                for (int j = i+1; j < prices.length; j++){
                    if (prices[j]-min > profit){
                        profit = prices[j]-min;
                    }
                }
            }
        }

        return profit;
    }
}
