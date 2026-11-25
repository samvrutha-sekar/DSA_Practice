class Solution:
    def maxPathSum(self, root):
        self.ans = float('-inf')

        def solve(node):
            if node is None:
                return 0

            left = max(0, solve(node.left))
            right = max(0, solve(node.right))

            self.ans = max(self.ans, left + right + node.val)

            return node.val + max(left, right)

        solve(root)
        return self.ans