# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        skip = head
        dskip = head
        while dskip != None:
            skip = skip.next
            dskip = dskip.next
            if dskip == None:
                return False
            else:
                dskip = dskip.next
            if skip == dskip:
                return True
        return False
