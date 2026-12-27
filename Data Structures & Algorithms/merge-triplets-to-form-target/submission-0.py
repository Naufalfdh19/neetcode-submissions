class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        poss = []
        for triple in triplets:
            if triple[0] == target[0] and triple[1] <= target[1] and triple[2] <= target[2]:
                poss.append(triple)
            elif triple[0] <= target[0] and triple[1] == target[1] and triple[2] <= target[2]:
                poss.append(triple)
            elif triple[0] <= target[0] and triple[1] <= target[1] and triple[2] == target[2]:
                poss.append(triple)

        res = [False]*3
        for triple in poss:
            if triple[0] == target[0]:
                res[0] = True
            if triple[1] == target[1]:
                res[1] = True
            if triple[2] == target[2]:
                res[2] = True

        return all(res)
