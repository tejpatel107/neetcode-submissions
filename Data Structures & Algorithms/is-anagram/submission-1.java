class Solution {
    public boolean isAnagram(String s, String t) {
        
        if (s.length() != t.length()) {
            return false;
        }

        HashMap<Character, Integer> countS = new HashMap<>();
        HashMap<Character, Integer> countT = new HashMap<>();

        for (int i = 0; i < s.length(); i++) {
            char sc = s.charAt(i);
            char tc = t.charAt(i);

            countS.put(sc, countS.getOrDefault(sc, 0) + 1);
            countT.put(tc, countT.getOrDefault(tc, 0) + 1);
        }

        return countS.equals(countT);
    }
}
