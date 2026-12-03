class Solution {
    public int tribonacci(int n) {
        int[] num=new int[39];
        num[0]=0;
        num[1]=1;
        num[2]=1;
        for(int i=3;i<39;i++){
            num[i]=num[i-1]+num[i-2]+num[i-3];
        }
        return num[n];
    }
}