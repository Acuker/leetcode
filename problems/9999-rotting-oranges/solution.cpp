class Solution {
public:
    int orangesRotting(vector<vector<int>>& grid) {
        int m = grid.size(), n = grid[0].size();
        vector<vector<int>> a = grid;   // a：上一轮快照，只用于判断
        int minutes = 0;

        while (true) {
            bool hasFresh = false;
            bool changed  = false;

            for (int i = 0; i < m; ++i) {
                for (int j = 0; j < n; ++j) {
                    if (a[i][j] != 1) continue;   // 只看 a 中还是新鲜的
                    hasFresh = true;
                    // 关键：用 a（上一轮快照）判断邻居，防止同一轮连锁感染
                    if ((i > 0     && a[i - 1][j] == 2) ||
                        (i < m - 1 && a[i + 1][j] == 2) ||
                        (j > 0     && a[i][j - 1] == 2) ||
                        (j < n - 1 && a[i][j + 1] == 2)) {
                        grid[i][j] = 2;   // 更新写到 grid，不污染判断源 a
                        changed = true;
                    }
                }
            }

            if (!hasFresh) return minutes;   // 没有新鲜橘子 -> 结束
            if (!changed)  return -1;        // 有新鲜但感染不动 -> -1

            a = grid;   // 每轮结束：a = grid，快照推进（你的思路核心）
            ++minutes;
        }
    }
};