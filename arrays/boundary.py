class Solution:
    def boundary(self, root):
        if not root:
            return []

        if not root.left and not root.right:
            return [root.data]

        ans = [root.data]

        # Left Boundary
        def leftBoundary(node):
            while node:
                if node.left or node.right:
                    ans.append(node.data)

                if node.left:
                    node = node.left
                else:
                    node = node.right

        # Leaf Nodes
        def leaves(node):
            if not node:
                return

            if not node.left and not node.right:
                ans.append(node.data)
                return

            leaves(node.left)
            leaves(node.right)

        # Right Boundary
        def rightBoundary(node):
            temp = []

            while node:
                if node.left or node.right:
                    temp.append(node.data)

                if node.right:
                    node = node.right
                else:
                    node = node.left

            ans.extend(temp[::-1])

        leftBoundary(root.left)
        leaves(root)
        rightBoundary(root.right)

        return ans