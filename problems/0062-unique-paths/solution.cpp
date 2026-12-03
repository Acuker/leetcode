class Solution {
public:
    int uniquePaths(int m, int n) {
        long long sum=1;
        for(int i=1;i<m;i++)
        {
            sum=sum*(n+i-1)/i;
        }
        return sum;
    }
};
