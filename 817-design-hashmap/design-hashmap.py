class MyHashMap:
    

    def __init__(self):
        self.SIZE = 15000
        self.mpp = [[] for _ in range(self.SIZE)]

    def hash(self, key: int):
        return key % self.SIZE

    def put(self, key: int, value: int) -> None:
        h = self.hash(key)

        for x in self.mpp[h]:
            if x[0] == key:
                x[1] = value
                return
        
        self.mpp[h].append([key, value])

    def get(self, key: int) -> int:
        h = self.hash(key)

        for x in self.mpp[h]:
            if x[0] == key:
                return x[1]
        
        return -1

    def remove(self, key: int) -> None:
        h = self.hash(key)

        for i in range(len(self.mpp[h])):
            if self.mpp[h][i][0] == key:
                self.mpp[h].pop(i)
                return


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)