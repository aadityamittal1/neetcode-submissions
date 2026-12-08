# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head == None or head.next == None or head.next.next == None:
            return False
        
        sp = head
        fp = head
        while fp.next != None:
            if fp.next.next == None:
                return False
            fp = fp.next.next
            sp = sp.next
            if sp == fp:
                return True
            

        return False
