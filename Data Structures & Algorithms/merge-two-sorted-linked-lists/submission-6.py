# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        if list1 and list2:
            
            curr1, curr2 = list1, list2

            if curr1.val <= curr2.val:
                head = curr1
                curr = curr1
                curr1 = curr1.next
            else:
                head = curr2
                curr = curr2
                curr2 = curr2.next

        elif list1:
            head = list1
            curr = list1
            curr1 = list1.next
            curr2 = None
        
        elif list2:
            head = list2
            curr = list2
            curr2 = list2.next  
            curr1 = None
        
        else:
            return None


        while curr1 or curr2:
            if curr1 and curr2:
                if curr1.val <= curr2.val:
                    curr.next = curr1
                    curr = curr.next
                    curr1 = curr1.next
                else:
                    curr.next = curr2
                    curr = curr.next
                    curr2 = curr2.next
            
            elif curr1:
                curr.next = curr1
                curr = curr.next
                curr1 = curr1.next

            else:
                curr.next = curr2
                curr = curr.next
                curr2 = curr2.next
        
        return head






