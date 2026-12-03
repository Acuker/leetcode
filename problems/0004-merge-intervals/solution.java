import java.util.*;
class Solution {
    public int[][] merge(int[][] intervals) {
        if(intervals.length==0) return new int[0][];
        Arrays.sort(intervals,(a,b)->a[0]-b[0]);
        List<int[]> res=new ArrayList<>();
        res.add(intervals[0]);
        for(int[] cur:intervals){
            int[] last=res.get(res.size()-1);
            if(last[1]>=cur[0]) last[1]=Math.max(last[1],cur[1]);
            else res.add(cur);
        }
        return res.toArray(new int[res.size()][]);
    }
}



// class Solution {
//     public int[][] merge(int[][] intervals) {
//         if (intervals == null || intervals.length == 0) {
//             return new int[0][];
//         }
//         // 按区间起点升序排序
//         java.util.Arrays.sort(intervals, (a, b) -> a[0] - b[0]);

//         java.util.List<int[]> res = new java.util.ArrayList<>();
//         res.add(intervals[0]);

//         for (int i = 1; i < intervals.length; i++) {
//             int[] last = res.get(res.size() - 1);
//             int curStart = intervals[i][0];
//             int curEnd = intervals[i][1];

//             if (last[1] >= curStart) {
//                 // 合并，更新右端
//                 last[1] = Math.max(last[1], curEnd);
//             } else {
//                 res.add(intervals[i]);
//             }
//         }
//         return res.toArray(new int[res.size()][]);
//     }
// }
