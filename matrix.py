class Matrix:
    def __init__(self, rows: list[list[int]]) -> None:
        if rows and any(len(row) != len(rows[0]) for row in rows):
            raise ValueError("строки разной длины")
        self.rows = rows

    @property
    def shape(self) -> tuple[int, int]:
        return len(self.rows), (len(self.rows[0]) if self.rows else 0)

    def transpose(self) -> "Matrix":
        return Matrix([list(col) for col in zip(*self.rows)])

    def determinant(self):
        height, width = self.shape
        if height != width:
            raise ValueError("матрица не квадратная")
        r = self.rows
        if height == 1:
            return r[0][0]
        if height == 2:
            return r[0][0] * r[1][1] - r[0][1] * r[1][0]
        if height == 3:
            return (
                r[0][0] * (r[1][1] * r[2][2] - r[1][2] * r[2][1])
                - r[0][1] * (r[1][0] * r[2][2] - r[1][2] * r[2][0])
                + r[0][2] * (r[1][0] * r[2][1] - r[1][1] * r[2][0])
            )
        raise NotImplementedError("определитель только для 1x1, 2x2, 3x3")

    def __add__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented
        if self.shape != other.shape:
            raise ValueError("размеры не совпадают")
        return Matrix([[a + b for a, b in zip(r1, r2)] for r1, r2 in zip(self.rows, other.rows)])

    def __matmul__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented
        if self.shape[1] != other.shape[0]:
            raise ValueError("число столбцов A != число строк B")
        cols = list(zip(*other.rows))
        return Matrix([[sum(a * b for a, b in zip(row, col)) for col in cols] for row in self.rows])

    @classmethod
    def identity(cls, n: int):
        return cls([[1 if i == j else 0 for j in range(n)] for i in range(n)])


class SquareMatrix(Matrix):
    def __init__(self, rows: list[list[int]]) -> None:
        super().__init__(rows)
        height, width = self.shape
        if height != width:
            raise ValueError("не квадратная")

    def power(self, exp: int) -> "SquareMatrix":
        if exp < 0:
            raise ValueError("степень должна быть неотрицательной")
        if exp == 0:
            return SquareMatrix.identity(self.shape[0])
        result = self
        for _ in range(exp - 1):
            result = result @ self
        return SquareMatrix([list(row) for row in result.rows])