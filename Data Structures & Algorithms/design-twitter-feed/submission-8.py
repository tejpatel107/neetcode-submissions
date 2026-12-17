class Twitter:

    def __init__(self):
        self.users = {}
        self.followDict = {}
        self.tweetCount = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetCount += 1
        if userId in self.users:
            heapq.heappush(self.users[userId],(-self.tweetCount,tweetId))
        else:
            self.users[userId] = [(-self.tweetCount, tweetId)]

    def getNewsFeed(self, userId: int) -> List[int]:
        
        tweets = [] # min heap
        numOfTweets = 10
        if userId in self.users:
            for count, tweetId in self.users[userId]:
                heapq.heappush(tweets, (-count,tweetId))
                if len(tweets) > 10:
                    heapq.heappop(tweets)

        if userId in self.followDict:
            for user in self.followDict[userId]:
                for count,tweetId in self.users[user]:
                    heapq.heappush(tweets, (-count,tweetId))
                    if len(tweets) > 10:
                        heapq.heappop(tweets)
        
        print(userId, tweets)
        maxHeap = [] 
        while tweets:
            count, tweet = heapq.heappop(tweets)
            heapq.heappush(maxHeap, (-count, tweet))
        
        res = []
        while maxHeap:
            count, tweet = heapq.heappop(maxHeap)
            res.append(tweet)
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return

        if followerId in self.followDict:
            self.followDict[followerId].add(followeeId)
        else:
            self.followDict[followerId] = set([followeeId])
        
    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.followDict and followeeId in self.followDict[followerId]:
            self.followDict[followerId].remove(followeeId)
