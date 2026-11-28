class Solution:
    def buildMinHeap(self, nums):
        n = len(nums)

        for i in range(n // 2 - 1, -1, -1):
            self.heapify(nums, n, i)

        return nums

    def heapify(self, nums, n, i):
        smallest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < n and nums[left] < nums[smallest]:
            smallest = left

        if right < n and nums[right] < nums[smallest]:
            smallest = right

        if smallest != i:
            nums[i], nums[smallest] = nums[smallest], nums[i]
            self.heapify(nums, n, smallest)