class Solution {
    public int maxSubArray(int[] nums) {
        int preSum=0;
        int minPre=0;
        int ans=Integer.MIN_VALUE;
        for(int x:nums){
            preSum+=x;//前缀和计算
            ans=Math.max(ans,preSum-minPre);
            minPre=Math.min(minPre,preSum);
        }
        return ans;
    }
}
