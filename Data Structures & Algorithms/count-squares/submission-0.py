class CountSquares:

    def __init__(self):
        self.points = {}

    def add(self, point: List[int]) -> None:
        tuple_point = tuple(point)
        self.points[tuple_point] = self.points.get(tuple_point, 0) + 1

    def count(self, point: List[int]) -> int:
        x2, y2 = point
        final_res = 0

        for (x1, y1), cnt in self.points.items():
            dx, dy = x2 - x1, y2 - y1
            if dx == 0 or abs(dx) != abs(dy):
                continue

            c1, c2 = (x2, y1), (x1, y2)
            if c1 in self.points and c2 in self.points:
                final_res += cnt * self.points[c1] * self.points[c2]

        return final_res