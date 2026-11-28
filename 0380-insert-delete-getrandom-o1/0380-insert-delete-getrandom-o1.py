class RandomizedSet:

    def __init__(self):
        self.value=[]
        self.validx={}

    def insert(self, val: int) -> bool:
        if val in self.validx:
            return False
        self.validx[val]=len(self.value)
        self.value.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.validx:
            return False
        idx=self.validx[val]
        self.validx[self.value[-1]]=idx
        del self.validx[val]
        self.value[idx]=self.value[-1]
        self.value.pop()
        return True

    def getRandom(self) -> int:
        idx=random.randint(0,len(self.value)-1)
        return self.value[idx]


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()