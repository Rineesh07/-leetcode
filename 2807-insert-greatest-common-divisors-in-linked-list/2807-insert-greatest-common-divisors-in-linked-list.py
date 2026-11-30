# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if head is None or head.next is None :
            return head
        curr = head
        while curr and curr.next:
            a = curr.val
            b = curr.next.val
            print(a,b)

            while b != 0:
                r = a % b 
                a = b
                b = r
            print(a)

            new_node = ListNode(a)
            new_node.next = curr.next
            curr.next = new_node
            curr = new_node.next
            
        return head
        