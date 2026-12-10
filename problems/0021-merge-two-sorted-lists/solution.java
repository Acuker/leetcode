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
    public ListNode mergeTwoLists(ListNode list1, ListNode list2) {
        if(list1==null)
            return list2;
        if(list2==null)
            return list1;
       ListNode dummy=new ListNode(-1);
       ListNode cur=dummy;
       while(list1!=null && list2!=null){
        cur.next=(list1.val<=list2.val)?list1:list2;
        cur=cur.next;
        if(cur==list1)
            list1=list1.next;
        else 
            list2=list2.next;
        
       }
       cur.next=list1 == null ? list2 : list1;
        return dummy.next;
       }

    }



