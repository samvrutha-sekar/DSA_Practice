class Solution:
    def getInorder(self, root):
        ans = []
        curr = root

        while curr:
            if curr.left is None:
                ans.append(curr.data)
                curr = curr.right

            else:
                prev = curr.left

                while prev.right and prev.right != curr:
                    prev = prev.right

                if prev.right is None:
                    prev.right = curr
                    curr = curr.left

                else:
                    prev.right = None
                    ans.append(curr.data)
                    curr = curr.right

        return ans