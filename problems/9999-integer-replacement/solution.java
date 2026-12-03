class Solution {
    public int integerReplacement(int n) {
        return integerReplacement(n, new HashMap<>());
    }

    private int integerReplacement(long n, Map<Long, Integer> memo) {
        if (n == 1) {
            return 0;
        }
        if (memo.containsKey(n)) {
            return memo.get(n);
        }
        int min;
        if (n % 2 == 0) {
            min = integerReplacement(n >> 1, memo) + 1;
        } else {
            min = Math.min(integerReplacement(n + 1, memo), integerReplacement(n - 1, memo)) + 1;
        }
        memo.put(n, min);
        return min;
    }
}

