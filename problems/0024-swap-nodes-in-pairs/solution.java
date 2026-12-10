/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */
class Solution {
    public ListNode swapPairs(ListNode head) {
        if(head == null)
            return head;
        ListNode dummy = new ListNode(0, head);
        ListNode pre = dummy; // pre：上一组的尾节点，用来接新交换好的节点对
        ListNode slow = head;

        // 有两个节点才交换
        while(slow != null && slow.next != null){
            ListNode fast = slow.next;

            // 交换 slow、fast
            slow.next = fast.next;
            fast.next = slow;
            pre.next = fast; // 把前面链表接到新的队首，防止断链

            // 指针挪到下一对
            pre = slow;
            slow = slow.next;
        }
        return dummy.next;
    }
}
