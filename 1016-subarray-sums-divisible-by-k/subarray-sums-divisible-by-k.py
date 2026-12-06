class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        map = {0:1}
        count = 0
        prefixsum = 0
        for i in range(0,len(nums)):
            prefixsum += nums[i]
            rem = prefixsum%k
            if rem in map:
                count += map[rem]
            map[rem] = map.get(rem,0)+1
        return count



             














        # count = 0 
        # for i in range(0,len(nums)):
        #     total = 0
        #     for j in range(i,len(nums)):
        #         total+=nums[j]
        #         if total%k==0:
        #             count+=1
        # return count

        