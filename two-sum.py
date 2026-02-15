def twosum(nums, target):
    low = 0
    high = len(nums) - 1

    while low < high:
        current_sum = nums[low] + nums[high]

        if current_sum == target:
            return True

        elif current_sum < target:
            low += 1

        else:
            high -= 1

    return False
