class TimeMap:

    def __init__(self):
        self.store = {} # key: list of [val, timestamp]

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        self.store[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        res = ""
        
        l, r = 0, len(self.store[key]) - 1

        while l <= r:
            mid = (l+r)//2
            if self.store[key][mid][1] == timestamp:
                res = self.store[key][mid][0]
                return res
            elif self.store[key][mid][1] < timestamp:
                res = self.store[key][mid][0]
                l = mid + 1
            else: # most recent so we only update if res is less or equal to timestamp?
                r = mid - 1
        return res