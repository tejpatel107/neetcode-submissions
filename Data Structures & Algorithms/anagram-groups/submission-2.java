class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        HashMap<String, List<String>> map = new HashMap<>();

        int len = strs.length;
        for (int i = 0; i < len; i++) {
            HashMap<String, TreeMap<Character, Integer>> angStrToCountsMap =
                formAnagramStrToCountsMap(strs[i]);
            String angStr = angStrToCountsMap.keySet().iterator().next();

            List<String> angStrs = map.getOrDefault(angStr, new ArrayList<String>());
            angStrs.add(strs[i]);
            map.put(angStr, angStrs);
        }

        return new ArrayList<List<String>>(map.values());
    }

    public HashMap<String, TreeMap<Character, Integer>> formAnagramStrToCountsMap(String str) {
        
        TreeMap<Character, Integer> counts = new TreeMap<>();
        for (char c : str.toCharArray()) {
            counts.put(c, counts.getOrDefault(c, 0) + 1);
        }

        StringBuilder sb = new StringBuilder();
        for (Map.Entry<Character, Integer> e : counts.entrySet()) {
            sb.append(e.getKey()).append(e.getValue());
        }

        // {"a1b1c1": Map<char,int> }
        HashMap<String, TreeMap<Character, Integer>> res = new HashMap<>();
        res.put(sb.toString(), counts);
        return res;
    }
}
