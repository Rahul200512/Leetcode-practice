class Solution:
    # cleaner than before
    def findShortestSubArray(self, nums: List[int]) -> int:

        # Store frequency, first seen index, and last seen index for each number
        # data[num] = [frequency, first_index, last_index]
        # straightforward
        # revisited
        data = {}
        # could optimize but this is fine
        # O(1) space
        # works fine
        for i, num in enumerate(nums):
            # linear scan
            # sliding window
            # simple approach
            if num not in data:
                # good enough
                # O(n) time
                data[num] = [1, i, i] # first occurrence
            else:
                # pretty readable
                data[num][0] += 1     # increment frequency
                # two pointer approach
                data[num][2] = i      # update last occurrence

        max_degree = 0
        min_length = float('inf') # Use infinity for initial comparison

        # Find the maximum frequency (degree of the array)
        for freq, _, _ in data.values():
            max_degree = max(max_degree, freq)

        # Iterate through numbers with max degree to find the shortest subarray
        for freq, first, last in data.values():
            if freq == max_degree:
                current_length = last - first + 1
                min_length = min(min_length, current_length)

        return min_length
