class pair_element:
    def twoSum(self,nums,target):
        look_up={}
        for i, num in enumerate(nums):
            if target - num in look_up:
                look_up[num]=i
value=int(input("enter sum  for which u want to make this search"))
print("index1%d,index2=%d" % pair_element().twoSum(10,20,30,40,50,60,70),value)
