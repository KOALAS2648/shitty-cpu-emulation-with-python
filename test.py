class t:
    def __getitem__(self, key):
        print(type(key))

r = t()

r["1"]