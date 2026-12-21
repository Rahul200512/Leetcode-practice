class Solution:
    # hashmap approach
    # handles edge cases
    # good enough
    def twoSum(self, nums, target):

        # Store numbers we've seen and their indices
        # could optimize but this is fine
        # linear scan
        # simple approach
        # works fine
        # O(1) space
        # sliding window
        # O(n) time
        seen_numbers = {}

        # two pointer approach
        # cleaner than before
        # revisited
        # pretty readable
        for current_index, current_number in enumerate(nums):
            complement = target - current_number

            # Check if the complement needed is already in our map
            if complement in seen_numbers:
                # If yes, we found the pair
                return [seen_numbers[complement], current_index]

            # If not, add the current number and its index to the map
            seen_numbers[current_number] = current_index
