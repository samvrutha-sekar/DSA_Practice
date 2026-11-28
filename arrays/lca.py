class Solution:
    def lca(self, root, p, q):
        while root:
            if p < root.data and q < root.data:
                root = root.left
            elif p > root.data and q > root.data:
                root = root.right
            else:
                return root
        return None