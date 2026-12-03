class Solution {
public:
    int findKthLargest(vector<int>& nums, int k) {
        return findK(nums,0,nums.size()-1,k);
    }
    int findK(vector<int>&nums,int p,int r,int k) {
         int q = partition(nums,p,r);
         if(q-p+1==k) return nums[q];
         else if(q-p+1>k) {
             return findK(nums,p,q-1,k);
         }
         else
            return findK(nums,q+1,r,k-q+p-1);
    }
    void exchange(vector<int>&nums,int i,int j) {
        swap(nums[i],nums[j]);
    }
    int  partition(vector<int>&nums,int p,int r) {
        int i = rand()%(r-p+1)+p;
        exchange(nums,r,i);
        int x = nums[r];
        i=p-1;
        for(int k=p;k<=r-1;++k) {
            if(nums[k]>=x) {
                ++i;
                exchange(nums,k,i);
            }
        }
        exchange(nums,i+1,r);
        return i+1;
    }
};