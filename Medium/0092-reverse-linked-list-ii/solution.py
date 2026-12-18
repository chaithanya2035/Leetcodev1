# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        if left==right:
            return head
        curr=head
        before=None
        for i in range(left-1):
            before=curr
            curr=curr.next
        start=curr
        prev=None
        nxt=None
        for i in range(right-left+1):
            if curr:
                nxt=curr.next
                curr.next=prev
                prev=curr
                curr=nxt
        if before:
            before.next = prev
        else:
            head = prev
        start.next=curr
        return head
