class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        HashMap<String, List<String>> map = new HashMap<>();

        int len = strs.length;
        for (int i = 0; i < len; i++) {

            String angStr = formAnagramStrToCountsMap(strs[i]);

            List<String> angStrs = map.getOrDefault(angStr, new ArrayList<String>());
            angStrs.add(strs[i]);
            map.put(angStr, angStrs);
        }

        return new ArrayList<List<String>>(map.values());
    }

    public String formAnagramStrToCountsMap(String str) {
        
        TreeMap<Character, Integer> counts = new TreeMap<>();
        for (char c : str.toCharArray()) {
            counts.put(c, counts.getOrDefault(c, 0) + 1);
        }

        StringBuilder sb = new StringBuilder();
        for (Map.Entry<Character, Integer> e : counts.entrySet()) {
            sb.append(e.getKey()).append(e.getValue());
        }

        return sb.toString();
    }
}
