class CountSquares:

    def __init__(self):
        self.points = defaultdict(lambda: defaultdict(int))

    def add(self, point: List[int]) -> None:
        x, y = point
        self.points[x][y] += 1

    def count(self, point: List[int]) -> int:
        x, y = point
        result = 0

        if x not in self.points:
            return 0

        for other_y, vertical_count in self.points[x].items():

            side = abs(other_y - y)

            if side == 0:
                continue

            for other_x in [x - side, x + side]:

                if other_x not in self.points:
                    continue

                column = self.points[other_x]

                if y not in column:
                    continue

                if other_y not in column:
                    continue

                horizontal_count = column[y]
                diagonal_count = column[other_y]

                result += vertical_count * horizontal_count * diagonal_count

        return result
        