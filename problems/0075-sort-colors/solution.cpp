class Solution {
public:
    void sortColors(vector<int>& nums) {
        int n=end(nums)-begin(nums);
        for(int i=0;i<n;i++)
        {
            int min=nums[i];
            int idx=i;
            for(int i1=i+1;i1<n;i1++)
            {
                if(nums[i1]<min)
                {
                    min=nums[i1];
                    idx=i1;
                }
            }
            if(idx!=i)
            {
                nums[idx]=nums[i];
                nums[i]=min;
            }
        }
    }
};