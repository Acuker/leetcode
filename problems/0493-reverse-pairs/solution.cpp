class Solution {
private:
    //左边有序部分为nums[0, mid], 右边有序部分为nums[mid+1, right]
    int orderedVecPairs(const vector<int>& nums, int left, int mid, int right) {
        if (left >= right) return 0;
        int res = 0;
        for (int i = left,j = mid + 1; i <= mid; ++i) { //对每个j, 找到满足nums[i] > 2 * nums[j]的i. 则此时i右边(到mid)的一定也都是大于等于nums[j] * 2的
            while (j <= right && ((nums[i] >> 1) + (nums[i] & 1)) > nums[j]) {   //不能直接用除法, 因为会直接舍弃小数
                res += mid - i + 1; //统计i右边到mid的数量, 这些数字都满足> 2 * nums[j]
                ++j;
            }
        }
        return res;
    }

    void merge(vector<int>& nums, int left, int mid, int right) {   //合并数组
        int aux[right - left + 1];
        //元素统一拷贝到指定数组, 注意偏移量为left
        for (int i = left; i <= right; ++i) {
            aux[i-left] = nums[i];
        }
        //i和j分别是左右两侧的游标
        for (int i = left, j = mid + 1, k = left; k <= right; ++k) {
            if (i > mid || (j <= right && aux[i-left] >= aux[j-left])) {    //如果左边的被取完了, 或者两边都有盈余,但左边的元素比右边的元素大, 则我们用右边的元素
                nums[k] = aux[j++ - left];
            }
            else {
                nums[k] = aux[i++ - left];
            }
        }
    }

    int mergeSort(vector<int>& nums, int left, int right) {
        if (left >= right) return 0;
        int mid = ((right - left) >> 1) + left;
        int res = mergeSort(nums, left, mid) + mergeSort(nums, mid+1, right) + orderedVecPairs(nums, left, mid, right);
        merge(nums, left, mid, right);
        return res;
    }
public:
    int reversePairs(vector<int>& nums) {
        if (nums.empty()) return 0;
        return mergeSort(nums, 0, nums.size()-1);
    }
};