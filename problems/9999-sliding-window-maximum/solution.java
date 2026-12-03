import java.util.PriorityQueue;

class Solution {
    public int[] maxSlidingWindow(int[] nums, int k) {
        int n = nums.length;
        int[] ans = new int[n - k + 1];
        // 大根堆：int[]{val, index}，值大的放堆顶
        PriorityQueue<int[]> maxHeap = new PriorityQueue<>((a, b) -> b[0] - a[0]);

        for (int i = 0; i < n; i++) {
            maxHeap.offer(new int[]{nums[i], i});

            // 窗口已经凑够k个元素，开始记录答案
            if (i >= k - 1) {
                // 懒删除：堆顶下标超出窗口左边界，弹出
                while (maxHeap.peek()[1] < i - k + 1) {
                    maxHeap.poll();
                }
                ans[i - k + 1] = maxHeap.peek()[0];
            }
        }
        return ans;
    }
}
