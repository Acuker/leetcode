class Solution {
public:
    vector<int> searchRange(vector<int>& nums, int target) {
        return {seachLeftOrRightBound(nums,target,"left"),seachLeftOrRightBound(nums,target,"right")};
    

    }
private:
    int seachLeftOrRightBound(vector<int>& nums, int target,const string &bound)
    {
        int left=0,right=nums.size()-1,res=-1;
        while(left<=right)
        {
            int mid=(left+right)>>1;
            if(nums[mid]<target)
                left=mid+1;
            else if(nums[mid]>target)
                right=mid-1;
            else
            {
                res=mid;
                if(bound=="left")
                    right=mid-1;
                else if(bound=="right")
                    left=mid+1;
                    else{}
            }
            
        }
        return res;
    }
};