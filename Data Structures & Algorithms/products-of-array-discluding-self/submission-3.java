class Solution {
    public int[] productExceptSelf(int[] nums) {
        List<Integer> list = new ArrayList<>();
        for (int num : nums) {
            list.add(num);
        }

        int size = list.size();
        System.out.println(size);
        List<Integer> res = new ArrayList<>();

        int zeroes = Collections.frequency(list, 0);

        if (zeroes > 1) {

            for (int i = 0; i < size; i++) {
                res.add(0);
            }

            for (int i = 0; i < size; i++) {
                res.set(i, 0);
            }
            return res.stream().mapToInt(Integer::intValue).toArray();
        }

        if (zeroes > 0) {
            int zeroIdx = list.indexOf(0);

            int prod1 = calcProduct(list.subList(0, zeroIdx));
            int prod2 = calcProduct(list.subList(zeroIdx + 1, size));

            for (int i = 0; i < size; i++) {
                res.add(0);
            }

            res.set(zeroIdx, prod1 * prod2);

            return res.stream().mapToInt(Integer::intValue).toArray();
        }

        int product = calcProduct(list);

        for (int i = 0; i < size; i++) {
            res.add(product / list.get(i));
        }

        return res.stream().mapToInt(Integer::intValue).toArray();
    }

    public int calcProduct(List<Integer> nums) {
        int product = 1;

        for (int num : nums) {
            product *= num;
        }

        return product;
    }
}
