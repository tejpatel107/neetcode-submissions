class CountSquares:

    def __init__(self):
        self.points = defaultdict(int)
        self.pts = []

    def add(self, point: List[int]) -> None:
        self.points[tuple(point)] += 1
        self.pts.append(point)

    def count(self, point: List[int]) -> int:

        qx, qy = point
        res = 0

        for x, y in self.pts:

            if abs(qx - x) != abs(qy - y) or qx == x or qy == y:
               continue

            res += self.points[(x,qy)] * self.points[(qx,y)]

        return res
