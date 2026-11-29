class MyHashSet:

    def __init__(self):
        self.SIZE = 15000
        self.buckets = [[] for _ in range(self.SIZE)]

    def hash(self, key: int):
        return key % self.SIZE
    

    def add(self, key: int) -> None:
        h = self.hash(key)

        for x in self.buckets[h]:
            if x == key:
                return
        
        self.buckets[h].append(key)

    def remove(self, key: int) -> None:
        h = self.hash(key)

        if key in self.buckets[h]:
            self.buckets[h].remove(key)

    def contains(self, key: int) -> bool:
        h = self.hash(key)

        for x in self.buckets[h]:
            if key == x:
                return True
        
        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)