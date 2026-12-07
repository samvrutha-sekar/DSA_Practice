
class Solution:
    def largestBST(self, root):
        
        def solve(node):
            if not node:
                return float('inf'), float('-inf'), 0

            lmin, lmax, lsize = solve(node.left)
            rmin, rmax, rsize = solve(node.right)

            # Check whether current subtree is a BST
            if lmax < node.data < rmin:
                mini = min(node.data, lmin)
                maxi = max(node.data, rmax)
                size = lsize + rsize + 1

                return mini, maxi, size

            # Not a BST
            return float('-inf'), float('inf'), max(lsize, rsize)

        return solve(root)[2]
