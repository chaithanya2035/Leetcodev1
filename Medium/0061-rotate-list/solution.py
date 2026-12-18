# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        if head is None or head.next is None or k == 0:
            return head

        temp = head
        c = 0

        while temp is not None:
            c += 1
            temp = temp.next

        k = k % c

        for i in range(k):
            temp1 = head

            while temp1.next.next is not None:
                temp1 = temp1.next

            temp1.next.next = head
            head = temp1.next
            temp1.next = None

        return head
