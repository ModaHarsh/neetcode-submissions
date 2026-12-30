"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        
        if not head:
            return head

        curr = head
        prev = None
        
        hashMap = {}
        
        while curr:
            newNode = Node(0)
            if not prev:
                head2 = newNode
            else:
                prev.next = newNode
            newNode.val = curr.val
            
            hashMap[curr] = newNode

            prev = newNode
            curr = curr.next

        curr1 = head
        curr2 = head2
        while curr1:
            if not curr1.random:
                curr2.random = None
            else:
                curr2.random = hashMap[curr1.random]
            curr1 = curr1.next
            curr2 = curr2.next

        return head2