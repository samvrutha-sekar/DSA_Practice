class Solution:
    def bstFromPreorder(self, preorder):
        i = 0

        def build(bound):
            nonlocal i

            if i == len(preorder) or preorder[i] > bound:
                return None

            root = TreeNode(preorder[i])
            i += 1

            root.left = build(root.data)
            root.right = build(bound)

            return root

        return build(float('inf'))