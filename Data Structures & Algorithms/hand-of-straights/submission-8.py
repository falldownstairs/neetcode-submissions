class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        count = Counter(hand)

        if len(hand) % groupSize != 0:
            return False
        while count:
            start = min(count.keys())
            for i in range(groupSize):
                if start + i not in count.keys():
                    return False
                if count[start + i] == 1:
                    count.pop(start + i)
                else:
                    count[start + i] -= 1
        return True