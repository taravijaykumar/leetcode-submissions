class Solution:
    def findRestaurant(self, list1: List[str], list2: List[str]) -> List[str]:
        list1_map = {}
        list2_map = {}

        res = []
        min_sum = inf

        
        for i in range(len(list1)):
            list1_map[list1[i]] = i
        
        for i in range(len(list2)):
            if list2[i] in list1_map.keys():
                temp_sum = i + list1_map[list2[i]]
                if temp_sum < min_sum:
                    res = []
                    res.append(list2[i])
                    min_sum = temp_sum
                elif temp_sum == min_sum:
                    res.append(list2[i])

        return res
        