class Mem:
    def __init__(self) -> None:
        self.data = [0 for i in range(0, 1024)]
    def __setitem__(self, a, b):
        self.data[a] = b
    def __getitem__(self, a):
        return self.data[a]