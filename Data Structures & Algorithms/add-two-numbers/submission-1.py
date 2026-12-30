# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        ## basic coding porblem can be done easily
        
        string1 = ""
        string2 = ""
        head1, head2 = l1, l2
        
        curr = head1
        while curr:
            string1 += str(curr.val)
            curr = curr.next
        
        curr = head2
        while curr:
            string2 += str(curr.val)
            curr = curr.next
        
        number = int(string1[::-1]) + int(string2[::-1])
        string = str(number)
        string = string[::-1]

        prev = None
        for i in range(len(string)):
            if not prev:
                head = ListNode(int(string[i]))
                prev = head
                continue
            newNode = ListNode()
            prev.next = newNode
            newNode.val = int(string[i])
            prev = newNode

        return head





