class Solution {
public:
    vector<vector<string>> res;
    vector<string> path;
    vector<bool> forbiddenY; //j
    vector<bool> forbiddEx;  //i+j
    vector<bool> forbiddEx2; //j-i
    string line; //base string
    
    int N;
    vector<vector<string>> solveNQueens(int n) {
        forbiddEx.resize(2*(n-1) + 1, false);
        forbiddEx2.resize(2*(n-1) + n + 1, false);
        forbiddenY.resize(n, false);
        line.resize(n, '.');
        N = n;
        trace(n);
        return res;
    }

    void trace(int n){
        if(n==0) {
            res.push_back(path);
            return;
        }
        int i = N - n;
        for(int j=0;j<N;j++){
            if(forbiddenY[j] || forbiddEx2[j-i+N] || forbiddEx[j+i]) 
                continue;
            
            forbiddenY[j] = true;
            forbiddEx[j+i] = true; forbiddEx2[j-i+N] = true;
            auto line2 = line;
            line2[j] = 'Q';
            path.push_back(line2);
            trace(n-1);
            path.pop_back();
            forbiddenY[j] = false;
            forbiddEx[j+i] = false; forbiddEx2[j-i+N] = false;
        }

    }
};