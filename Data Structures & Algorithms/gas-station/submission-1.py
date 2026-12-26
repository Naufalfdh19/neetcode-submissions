class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        n = len(gas)
        total = 0
        for i in range(n):
            total += gas[i]-cost[i]
        
        if total < 0:
            return -1

        total = -1
        idx = -1
        for i in range(n):
            if gas[i]-cost[i] >= 0 and total < 0:
                idx = i
                total = gas[i]-cost[i]
            elif total >= 0:
                total += gas[i]-cost[i]
                if total < 0:
                    idx = -1
                    total = -1
            
    

        return idx

    