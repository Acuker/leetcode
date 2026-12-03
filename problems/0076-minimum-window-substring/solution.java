public class Solution {
    public String minWindow(String s, String t) {
        int[] countT = new int[128];
        int[] countS = new int[128];

        for (char c : t.toCharArray()) {
            countT[c]++;
        }

        int left = 0;
        int valid = 0; // 满足数量要求的字符种类数
        int start = 0;
        int minLen = Integer.MAX_VALUE;
        // t中不同字符的种类总数
        int needKind = 0;
        for (int i = 0; i < 128; i++) {
            if (countT[i] > 0) needKind++;
        }

        for (int right = 0; right < s.length(); right++) {
            char c = s.charAt(right);
            countS[c]++;

            if (countT[c] != 0 && countS[c] == countT[c]) {
                valid++;
            }

            // 所有种类都达标，窗口合法
            while (valid == needKind) {
                int windowLen = right - left + 1;
                if (windowLen < minLen) {
                    minLen = windowLen;
                    start = left;
                }

                char remove = s.charAt(left);
                if (countT[remove] != 0 && countS[remove] == countT[remove]) {
                    valid--;
                }
                countS[remove]--;
                left++;
            }
        }
        return minLen == Integer.MAX_VALUE ? "" : s.substring(start, start + minLen);
    }
}
