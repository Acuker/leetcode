class Solution {
    public double findMedianSortedArrays(int[] nums1, int[] nums2) {
        // 确保nums1是较短的数组，以优化二分查找效率
        if (nums1.length > nums2.length) {
            int[] temp = nums1;
            nums1 = nums2;
            nums2 = temp;
        }
        
        int m = nums1.length;
        int n = nums2.length;
        int totalLeft = (m + n + 1) / 2; // 左侧元素总数
        
        // 在nums1中寻找分割点
        int left = 0;
        int right = m;
        
        while (left < right) {
            int i = left + (right - left + 1) / 2; // nums1的分割点
            int j = totalLeft - i; // nums2的分割点
            
            if (nums1[i - 1] > nums2[j]) {
                // nums1分割点左侧元素太大，需要左移
                right = i - 1;
            } else {
                // 可以尝试右移分割点
                left = i;
            }
        }
        
        int i = left;
        int j = totalLeft - i;
        
        // 处理边界情况
        int nums1LeftMax = i == 0 ? Integer.MIN_VALUE : nums1[i - 1];
        int nums1RightMin = i == m ? Integer.MAX_VALUE : nums1[i];
        int nums2LeftMax = j == 0 ? Integer.MIN_VALUE : nums2[j - 1];
        int nums2RightMin = j == n ? Integer.MAX_VALUE : nums2[j];
        
        // 根据总数的奇偶性返回结果
        if ((m + n) % 2 == 1) {
            // 奇数，返回左侧最大值
            return Math.max(nums1LeftMax, nums2LeftMax);
        } else {
            // 偶数，返回左侧最大值和右侧最小值的平均值
            return (Math.max(nums1LeftMax, nums2LeftMax) + Math.min(nums1RightMin, nums2RightMin)) / 2.0;
        }
    }
}
