class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        hand.sort()

        hashmap = defaultdict(int)
        q = deque()
        for h in hand:
            hashmap[h] += 1
            q.append(h)

        while q:
            start_point = q.popleft()
            if start_point not in hashmap:
                continue

            for i in range(hashmap[start_point]):
                temp = start_point
                for i in range(groupSize-1):
                    temp += 1
                    if temp not in hashmap:
                        return False
                    else:
                        hashmap[temp] -= 1
                        if hashmap[temp] == 0:
                            del hashmap[temp]
                
                if start_point in hashmap:
                    del hashmap[start_point]
        
        
        return True
            


        