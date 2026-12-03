class Solution {
public:
    vector<string> readBinaryWatch(int turnedOn) {
        vector<string> ans;
        for(auto h = 0; h < 12; ++h) {
            for(auto m = 0; m < 60; ++m) {
                bitset<4> bth(h);
                bitset<7> btm(m);
                if(bth.count() + btm.count() == turnedOn) {
                    auto str = to_string(h) + ":" + (m < 10 ? "0" + to_string(m) : to_string(m));
                    ans.push_back(str);
                }
            }
        }
        return ans;
    }
};