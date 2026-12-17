# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        if not head:
            return 0
        fast = head
        slow = head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        curr = slow
        prev = None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        temp = head
        max_val = temp.val + prev.val
        while(prev):
            max_val = max(max_val,temp.val+prev.val)
            prev = prev.next
            temp = temp.next

        return max_val
