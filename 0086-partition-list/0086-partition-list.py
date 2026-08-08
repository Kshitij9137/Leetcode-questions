# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        curr = head
        dummy_1 = ListNode()
        tail_1 = dummy_1
        dummy_2 = ListNode()
        tail_2 = dummy_2

        while curr:
            if curr.val < x:
                tail_1.next = curr
                tail_1 = tail_1.next
            else:
                tail_2.next = curr
                tail_2 = tail_2.next
            curr = curr.next
            tail_2.next = None
        tail_1.next = dummy_2.next
        return dummy_1.next