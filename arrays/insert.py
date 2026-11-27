class Solution:
    def insertIntoBST(self, root, val):
        if root is None:
            return TreeNode(val)

        if val < root.data:
            root.left = self.insertIntoBST(root.left, val)
        else:
            root.right = self.insertIntoBST(root.right, val)

        return root