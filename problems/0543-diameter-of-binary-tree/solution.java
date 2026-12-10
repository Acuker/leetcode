/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
class Solution {
    int MaxD=0;
    public int diameterOfBinaryTree(TreeNode root) {
        depth(root);
        return MaxD;
    }

    public int depth(TreeNode root){
        if(root==null)
            return 0;
        int left= depth(root.left);
        int right=depth(root.right);
        // 当前节点作为拐弯点的路径长度（边）
        MaxD = Math.max(MaxD, left + right);
        // 返回深度：选更深的一边 + 当前节点
        return Math.max(left, right) + 1;
    }

}