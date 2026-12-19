# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        small = ListNode(0)
        large = ListNode(0)
        s = small
        l = large

        curr = head

        while curr:
            if curr.val < x:
                s.next = curr
                s = s.next
            else:
                l.next = curr
                l = l.next

            curr = curr.next

        l.next = None
        s.next =  large.next
        return small.next
