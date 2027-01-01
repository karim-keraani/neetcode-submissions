# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        curr = None
        head = None
        if (list1 is not None) and (list2 is not None):
            if list1.val <= list2.val :
                smaller = list1
                list1 = list1.next
            else :
                smaller = list2
                list2 = list2.next
            curr = smaller
            head = curr

        elif (list1 is not None) :
            curr = list1
            list1 = list1.next
            head = curr

        elif (list2 is not None) :
            curr = list2
            list2 = list2.next
            head = curr

        while ( list1 is not None ) and (list2 is not None):
            if list1.val <= list2.val :
                smaller = list1
                list1 = list1.next
            else :
                smaller = list2
                list2 = list2.next
            curr.next = smaller
            curr = curr.next
        
        while (list1 is not None) :
            curr.next = list1
            curr = curr.next
            list1 = list1.next

        while (list2 is not None) :
            curr.next = list2
            curr = curr.next
            list2 = list2.next

        return head

            
        
        