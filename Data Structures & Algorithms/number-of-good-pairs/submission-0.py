class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        dict = {}
        count = 0
        for num in nums:
            if num not in dict:
                dict[num] =1
            else:
                count += dict[num]
                dict[num] += 1
        return count