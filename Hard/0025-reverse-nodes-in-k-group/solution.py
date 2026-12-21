# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        dummy = ListNode(0,head)
        temp = head
        prev = dummy
        l = 0
        while temp:
            l+=1
            temp = temp.next

        n = l//k

        for i in range(n):
            curr = prev.next
            start = curr
            prev1 = None
            for j in range(k):
                temp = curr.next
                curr.next = prev1
                prev1 = curr
                curr = temp

            prev.next = prev1
            start.next = curr
            prev = start

        return dummy.next
