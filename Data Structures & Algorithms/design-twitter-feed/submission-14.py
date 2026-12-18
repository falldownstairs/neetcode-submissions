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
            for tweet in self.tweets[followed]:
                maxheap.append(tweet)
        heapq.heapify_max(maxheap)

        while len(maxheap) > 0 and len(res) < 10:
            tweet = heapq.heappop_max(maxheap)
            tweetId = tweet[1]
            res.append(tweetId)
        return res

        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)
