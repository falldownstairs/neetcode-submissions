class Twitter:

    def __init__(self):
        self.followMap = defaultdict(set)
        self.tweets = defaultdict(list)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append([self.time, tweetId])
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        maxheap = []
        res = []
        self.followMap[userId].add(userId)
        for followed in self.followMap[userId]:
            if len(self.tweets[followed]) > 0:
                index = len(self.tweets[followed]) - 1
                time, tweetId = self.tweets[followed][index]
                heapq.heappush_max(maxheap, [time, tweetId, followed, index])

        while len(maxheap) > 0 and len(res) < 10:
            time, tweetId, followed, index = heapq.heappop_max(maxheap)
            res.append(tweetId)
            if index > 0:
                index = index - 1
                time, tweetId = self.tweets[followed][index]
                heapq.heappush_max(maxheap, [time, tweetId, followed, index])
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)
