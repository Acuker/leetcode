class Solution {
public:
    int commonFactors(int a, int b) {
        int n=min(a,b),num = 0;
        for(n;n>=1;n--)
        {
            if(a%n==0&&b%n==0)
                num++;
        }
        return num;
    }
};