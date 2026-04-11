import atcoder.modint


class ModBinomialCoefficient:

    def __init__(self, n: int, k: int):
        assert n >= 0
        assert k >= 0
        self.n = n
        self.k = k
        self.value = atcoder.modint.Modint(1)
        for i in range(k):
            self.value *= n - i
            self.value *= atcoder.modint.Modint(k - i).inv()

    def move_to(self, n, k):
        self.inc_top(n - self.n)
        self.inc_bottom(k - self.k)

    def inc_top(self, delta: int = 1):
        assert self.n + delta >= 0
        if delta == 0:
            return
        if delta == 1:
            self.n += 1
            if self.n == self.k:
                self.value = atcoder.modint.Modint(1)
                return
            if self.n < self.k:
                return
            self.value *= self.n
            self.value *= atcoder.modint.Modint(self.n - self.k).inv()
            return
        if delta == -1:
            if self.n - 1 < self.k:
                self.n -= 1
                self.value = atcoder.modint.Modint(0)
                return
            self.value *= self.n - self.k
            self.value *= atcoder.modint.Modint(self.n).inv()
            self.n -= 1
            return
        if delta >= 0:
            for _ in range(delta):
                self.inc_top(1)
            return
        for _ in range(-delta):
            self.inc_top(-1)

    def inc_bottom(self, delta: int = 1):
        assert self.k + delta >= 0
        if delta == 0:
            return
        if delta == 1:
            self.value *= self.n - self.k
            self.value *= atcoder.modint.Modint(self.k + 1).inv()
            self.k += 1
            return
        if delta == -1:
            if self.n == self.k - 1:
                self.k -= 1
                self.value = atcoder.modint.Modint(1)
                return
            self.value *= self.k
            self.value *= atcoder.modint.Modint(self.n - self.k + 1).inv()
            self.k -= 1
            return
        if delta >= 0:
            for _ in range(delta):
                self.inc_bottom(1)
            return
        for _ in range(-delta):
            self.inc_bottom(-1)
