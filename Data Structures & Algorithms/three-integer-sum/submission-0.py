class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        main_list = []
        nums.sort()


        print(nums)
        for k in range(len(nums)):
            if k > 0 and nums[k] == nums[k-1]:
                continue
            i = k + 1
            j = len(nums) - 1
            while i < j:
                if nums[i] + nums[j] == -nums[k]:
                    main_list.append([nums[i],nums[j],nums[k]])
                    i += 1 
                    j -= 1
                    while i < j and nums[i] == nums[i-1]:
                        i+=1
                    while i < j and nums[j] == nums[j+1]:
                        j -= 1
                elif nums[i] + nums[j] < -nums[k]:
                    i +=1
                elif nums[i] + nums[j] > -nums[k]:
                    j -= 1
        return main_list