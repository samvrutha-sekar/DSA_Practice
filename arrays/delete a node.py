class Solution:
    def deleteNode(self, root, key):
        if not root:
            return None

        if key < root.data:
            root.left = self.deleteNode(root.left, key)

        elif key > root.data:
            root.right = self.deleteNode(root.right, key)

        else:
            if not root.left:
                return root.right
            if not root.right:
                return root.left

            temp = root.right
            while temp.left:
                temp = temp.left

            root.data = temp.data
            root.right = self.deleteNode(root.right, temp.data)

        return root