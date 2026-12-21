# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        list1 = ListNode(0)
        list2 = ListNode(0)
        i = 1
        temp1 = list1
        temp2 = list2
        temp = head

        while temp:
            if i % 2 == 1:
                temp1.next = temp
                temp1 = temp1.next
            else:
                temp2.next = temp
                temp2 = temp2.next
            temp = temp.next
            i+=1

        temp2.next = None
        temp1.next = list2.next
        return list1.next
