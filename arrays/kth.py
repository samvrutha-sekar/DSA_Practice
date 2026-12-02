class Solution:
    def kLargestSmall(self, root, k):
        arr = []

        def inorder(node):
            if node is None:
                return
            inorder(node.left)
            arr.append(node.data)
            inorder(node.right)

        inorder(root)

        return arr[k-1], arr[-k]