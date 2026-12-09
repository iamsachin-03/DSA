
# Definition for a binary tree node.
# LeetCode provides this class automatically.
#
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def buildTree(self, preorder, inorder):

        # OBSERVATION 1:
        # Preorder = Root -> Left -> Right
        # Inorder  = Left -> Root -> Right
        #
        # The first element of every preorder subtree
        # is its root.
        #
        # The root's position in inorder divides the
        # remaining nodes into left and right subtrees.

        # OPTIMIZATION:
        # Instead of searching for the root in inorder
        # during every recursive call, build a HashMap.
        #
        # Key   = Node value
        # Value = Its index in inorder
        #
        # This changes root-position lookup from O(N)
        # to O(1) average time.
        #
        # Example:
        # inorder = [9, 3, 15, 20, 7]
        #
        # inToIndex = {
        #     9: 0,
        #     3: 1,
        #     15: 2,
        #     20: 3,
        #     7: 4
        # }
        inToIndex = {
            num: i for i, num in enumerate(inorder)
        }

        # RECURSIVE FUNCTION:
        #
        # preStart, preEnd:
        # Define the current subtree's range in preorder.
        #
        # inStart, inEnd:
        # Define the current subtree's range in inorder.
        #
        # IMPORTANT:
        # We pass indices instead of creating sliced arrays.
        # This avoids additional array-copying overhead.

        def build(preStart, preEnd, inStart, inEnd):

            # BASE CASE:
            # If the current preorder range is empty,
            # this subtree has no nodes.
            #
            # Return None to indicate an empty child.
            #
            # Example:
            # If a node has no left child, the recursive
            # call for its left subtree returns None.
            if preStart > preEnd:
                return None

            # STEP 1: IDENTIFY THE ROOT.
            #
            # Preorder follows Root -> Left -> Right.
            # Therefore, the first element in the current
            # preorder range is always the root.
            rootVal = preorder[preStart]

            # STEP 2: FIND ROOT POSITION IN INORDER.
            #
            # HashMap provides the root's inorder index
            # in O(1) average time.
            #
            # This index tells us exactly where to split
            # the left and right subtrees.
            rootInIndex = inToIndex[rootVal]

            # STEP 3: CALCULATE LEFT SUBTREE SIZE.
            #
            # Inorder structure:
            #
            # [ Left Subtree | Root | Right Subtree ]
            #
            # The number of elements before the root
            # within the current inorder range is:
            #
            # leftSize = rootInIndex - inStart
            #
            # Example:
            # inStart = 0
            # rootInIndex = 1
            #
            # leftSize = 1 - 0 = 1
            #
            # This means the left subtree has one node.
            leftSize = rootInIndex - inStart

            # STEP 4: CREATE THE ROOT NODE.
            #
            # We know the root value, but its children
            # have not been constructed yet.
            #
            # We will attach them through recursion.
            root = TreeNode(rootVal)

            # STEP 5: CONSTRUCT THE LEFT SUBTREE.
            #
            # IMPORTANT DERIVATION:
            #
            # Preorder:
            # [ Root | Left Subtree | Right Subtree ]
            #
            # Root is at preStart.
            # Left subtree contains leftSize elements.
            #
            # Therefore, its preorder range is:
            #
            # Start = preStart + 1
            # End   = preStart + leftSize
            #
            # Inorder:
            # [ Left Subtree | Root | Right Subtree ]
            #
            # Therefore, its inorder range is:
            #
            # Start = inStart
            # End   = rootInIndex - 1
            #
            # We recursively construct this left subtree
            # and attach the returned node to root.left.
            root.left = build(
                preStart + 1,
                preStart + leftSize,
                inStart,
                rootInIndex - 1
            )

            # STEP 6: CONSTRUCT THE RIGHT SUBTREE.
            #
            # The right subtree begins after:
            # 1. The root itself.
            # 2. All leftSize nodes of the left subtree.
            #
            # Therefore, its preorder range is:
            #
            # Start = preStart + leftSize + 1
            # End   = preEnd
            #
            # Its inorder range is:
            #
            # Start = rootInIndex + 1
            # End   = inEnd
            #
            # Recursively construct the right subtree
            # and attach it to root.right.
            root.right = build(
                preStart + leftSize + 1,
                preEnd,
                rootInIndex + 1,
                inEnd
            )

            # STEP 7: RETURN THE CONSTRUCTED SUBTREE.
            #
            # At this point:
            # - Root node exists.
            # - Left subtree is attached.
            # - Right subtree is attached.
            #
            # Return this root to the parent recursive call.
            return root

        # INITIAL RECURSIVE CALL:
        #
        # Initially, both arrays represent the complete tree.
        #
        # Preorder range = [0, N-1]
        # Inorder range  = [0, N-1]
        #
        # The recursive function will keep dividing these
        # ranges until every node is constructed.
        n = len(preorder)

        return build(
            0, n - 1,
            0, n - 1
        )


# TIME COMPLEXITY: O(N)
#
# 1. Building the inorder HashMap takes O(N).
# 2. Every tree node is constructed exactly once.
# 3. Every HashMap lookup takes O(1) average time.
# 4. Each recursive call performs constant work apart
#    from its two recursive calls.
#
# Total: O(N) + O(N) = O(N).


# SPACE COMPLEXITY: O(N)
#
# 1. HashMap stores N inorder elements: O(N).
# 2. Recursion stack:
#    - Balanced tree: O(log N)
#    - Skewed tree: O(N)
#
# Worst-case auxiliary space = O(N).
#
# The constructed tree itself also occupies O(N) space.
