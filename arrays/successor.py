class Solution:
    def succPredBST(self, root, key):
        succ = -1
        pred = -1

        curr = root

        while curr:
            if curr.data < key:
                pred = curr.data
                curr = curr.right
            elif curr.data > key:
                succ = curr.data
                curr = curr.left
            else:
                temp = curr.left
                while temp:
                    pred = temp.data
                    temp = temp.right

                temp = curr.right
                while temp:
                    succ = temp.data
                    temp = temp.left

                break

        return [pred, succ]