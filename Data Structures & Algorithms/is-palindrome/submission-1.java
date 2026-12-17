class Solution {
    public boolean isPalindrome(String s) {
        
        String lowerCaseString = s.toLowerCase().replaceAll("[^a-zA-Z0-9]","");
        int length = lowerCaseString.length();
        System.out.println(lowerCaseString);
        for (int i = 0; i < length/2; i++){
            if (lowerCaseString.charAt(i) != lowerCaseString.charAt(length-1-i)) {
                return false;
            }
        }

        return true; 

    }
}
