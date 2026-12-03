class Solution {
public:
    typedef pair<int, int> pii;
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int, int> cnts;    // 记录每个元素出现的次数
        for (int x : nums) cnts[x]++;
        vector<pii> arr;
        for (auto &[num, cnt] : cnts) arr.emplace_back(cnt, num);
        nth_element(arr.begin(), arr.begin() + k - 1, arr.end(), greater<pii>());   // 快速选择
        vector<int> ans(k);
        for (int i = 0; i < k; i++) {   // 选择前k个
            ans[i] = arr[i].second;
        }
        return ans;
    }
};
