class Solution {
    public int fib(int n) {
        int[] num=new int[31];
        num[0]=0;
        num[1]=1;
        for(int i=2;i<31;i++){
            num[i]=num[i-1]+num[i-2];
        }
        return num[n];


        // int[] num = new int[50];
        // num[0] = 0;
        // num[1] = 1;
        // for(int i = 2; i < 31; i++)
        // {
        //     num[i] = num[i-1]+num[i-2];
        // }
        // return num[n];



    }
}

