class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        # Create the answer array [1, 2, 4, 6] -> [0, 0, 0, 0]
        answer = [0] * len(nums)

        # A. From left to right, calculate the prefix of each nums[i]
        prefix = 1
        for i in range(len(nums)):
            # 1. Update the answer[i] with its prefix value.
            answer[i] = prefix
            # 2. Multiply the current prefix with nums[i] for the next answer[i].
            prefix *= nums[i]

        # ^ This returns [1, 1, 2, 8].

        # B. Same logic, right to left, calculate the postfix of each nums[i]
        # nums   = [1, 2, 4, 6]
        # prefix = [1, 1, 2, 8]
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            # 1. Update answer to prefix * postfix.
            answer[i] *= postfix
            # ^ This returns:
            # a. [ 1,  1,  2, 8]
            # b. [ 1,  1, 12, 8]
            # c. [ 1, 24, 12, 8]
            # d. [48, 24, 12, 8]

            # 2. Update postfix to the new postfix.
            postfix *= nums[i]
            # ^ This returns:
            # a. postfix =  1 * 6 =  6
            # b. postfix =  6 * 4 = 24
            # c. postfix = 24 * 2 = 48

        return answer            