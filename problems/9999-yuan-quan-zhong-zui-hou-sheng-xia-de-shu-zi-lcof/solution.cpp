class Solution {
public:
    int lastRemaining(int n, int m) {
        int count=0;
        for(int i=2;i<=n;i++)
        {
            count=(count+m)%i;
        }
        return count;
    }
};