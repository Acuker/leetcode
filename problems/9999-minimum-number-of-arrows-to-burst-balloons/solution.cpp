class Solution {
public:
    static int mycmp(const vector<int> &a,const vector<int> &b)
    {
        return a[1]<b[1];
    }
    int findMinArrowShots(vector<vector<int>>& points) {
        if(points.size()<1)
            return 0;
        sort(points.begin(),points.end(),mycmp);
        int sum=1,end=points[0][1];
        for(int i=1;i<points.size();++i)
        {
            if(points[i][0]>end)
            {
                end=points[i][1];
                ++sum;
            }
        }
        return sum;
    }
};