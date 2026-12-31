# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head is None: 
            return False
        
        jumper = head
        normal = head

        while (True) :
            if jumper.next is not None and jumper.next.next is not None:
                jumper = jumper.next.next
            else : 
                return False

            if normal.next is not None :
                normal = normal.next
            if jumper == normal :
                return True
        
        # return jumper == normal

        