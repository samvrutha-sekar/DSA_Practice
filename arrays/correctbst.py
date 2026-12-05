
class Solution:
    def recoverTree(self, root):
        first = None
        middle = None
        last = None
        prev = None

        def inorder(node):
            nonlocal first, middle, last, prev

            if not node:
                return

            inorder(node.left)

            if prev and prev.data > node.data:
                if first is None:
                    first = prev
                    middle = node
                else:
                    last = node

            prev = node

            inorder(node.right)

        inorder(root)

        if last:
            first.data, last.data = last.data, first.data
        elif middle:
            first.data, middle.data = middle.data, first.data

        return root
