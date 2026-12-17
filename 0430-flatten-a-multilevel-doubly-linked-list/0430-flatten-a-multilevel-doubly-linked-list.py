"""
# Definition for a Node.
class Node:
    def __init__(self, val, prev, next, child):
        self.val = val
        self.prev = prev
        self.next = next
        self.child = child
"""

class Solution:
    def flatten(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # Time: O(N)) — every node is visited once.
        # Auxiliary space: O(D) — at most one saved next pointer per nested child level.
        
        if not head:
            return head

        stack = []
        curr = head

        while curr:

            if curr.child:

                # Save original next node for later
                if curr.next:
                    stack.append(curr.next)

                # Insert child list after current node
                child = curr.child

                curr.next = child
                child.prev = curr

                # Remove child pointer
                curr.child = None

            # If current list ends, resume saved next node
            if curr.next is None and stack:
                next_node = stack.pop()

                curr.next = next_node
                next_node.prev = curr

            curr = curr.next

        return head