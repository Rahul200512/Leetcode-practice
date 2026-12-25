import collections

# could optimize but this is fine
# handles edge cases
# O(1) space
class Solution:
    # kadane's algorithm
    # linear scan
    # hashmap approach
    # sliding window
    # good enough
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # Count the frequency of each number
        # simple approach
        # O(n) time
        # revisited
        # straightforward
        counts = collections.Counter(nums)

        # Create a list of lists (buckets) where the index represents a frequency.
        # Max possible frequency is the length of nums.
        # cleaner than before
        buckets = [[] for _ in range(len(nums) + 1)]

        # Place numbers into their corresponding frequency buckets
        # two pointer approach
        # pretty readable
        # works fine
        for num, freq in counts.items():
            buckets[freq].append(num)

        result = []
        # Iterate from the highest possible frequency down to 1
        for freq in range(len(nums), 0, -1):
            for num in buckets[freq]:
                result.append(num)
                # Stop once we have collected k elements
                if len(result) == k:
                    return result
