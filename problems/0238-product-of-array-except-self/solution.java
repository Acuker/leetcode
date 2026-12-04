class Solution {
    public int[] productExceptSelf(int[] nums) {
        int n=nums.length;
        int []answer=new int[n];
        int pre[]=new int[n];
        pre[0]=1;
        // System.out.println(pre[0]);
        for(int i=1;i<n;i++){
            pre[i]=nums[i-1]*pre[i-1];
            // System.out.println(pre[i]);
        }
        

        int last[]=new int[n];
        last[n-1]=1;
        for(int i=n-2;i>=0;i--){
            last[i]=last[i+1]*nums[i+1];
            //  System.out.println(last[i]);
        }

        for(int i=0;i<n;i++){
            answer[i]=last[i]*pre[i];
        }
        return answer;


    }
}