# Copyright (c) 2026 cris112212. MIT License — see LICENSE.
"""Dense matrix with determinant and basic linear algebra operations."""


def _dot(row: list, col: list) -> float:
    return sum(a * b for a, b in zip(row, col))


class Matrix:
    """Dense m×n matrix (1-indexed public API, 0-indexed internal storage)."""

    def __init__(self, rows: int, cols: int):
        self.rows = rows
        self.cols = cols
        self._data = [[0.0] * cols for _ in range(rows)]

    def __repr__(self) -> str:
        lines = [f"Matrix({self.rows}×{self.cols})"]
        for row in self._data:
            lines.append(" ".join(f"{v:8.4f}" for v in row))
        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Element access (1-indexed)
    # ------------------------------------------------------------------

    def get(self, row: int, col: int) -> float:
        return self._data[row - 1][col - 1]

    def set(self, row: int, col: int, value: float) -> None:
        self._data[row - 1][col - 1] = value

    def get_row(self, row: int) -> list:
        return list(self._data[row - 1])

    def get_col(self, col: int) -> list:
        return [self._data[r][col - 1] for r in range(self.rows)]

    def set_row(self, row: int, values: list) -> "Matrix":
        self._data[row - 1] = list(values)
        return self

    def set_col(self, col: int, values: list) -> "Matrix":
        for r in range(self.rows):
            self._data[r][col - 1] = values[r]
        return self

    # ------------------------------------------------------------------
    # Arithmetic
    # ------------------------------------------------------------------

    def __add__(self, other: "Matrix") -> "Matrix":
        result = Matrix(self.rows, self.cols)
        for r in range(1, self.rows + 1):
            for c in range(1, self.cols + 1):
                result.set(r, c, self.get(r, c) + other.get(r, c))
        return result

    def __mul__(self, value) -> "Matrix":
        if isinstance(value, Matrix):
            result = Matrix(self.rows, value.cols)
            for r in range(1, self.rows + 1):
                for c in range(1, value.cols + 1):
                    result.set(r, c, _dot(self.get_row(r), value.get_col(c)))
            return result
        # Scalar multiplication
        result = Matrix(self.rows, self.cols)
        for r in range(1, self.rows + 1):
            for c in range(1, self.cols + 1):
                result.set(r, c, self.get(r, c) * value)
        return result

    # ------------------------------------------------------------------
    # Structural operations
    # ------------------------------------------------------------------

    def copy(self) -> "Matrix":
        result = Matrix(self.rows, self.cols)
        for r in range(1, self.rows + 1):
            for c in range(1, self.cols + 1):
                result.set(r, c, self.get(r, c))
        return result

    def transpose(self) -> "Matrix":
        result = Matrix(self.cols, self.rows)
        for r in range(1, self.rows + 1):
            for c in range(1, self.cols + 1):
                result.set(c, r, self.get(r, c))
        return result

    def submatrix(self, skip_row: int, skip_col: int) -> "Matrix":
        """Return the (rows-1)×(cols-1) matrix with *skip_row* and *skip_col* removed."""
        result = Matrix(self.rows - 1, self.cols - 1)
        tr = 0
        for r in range(1, self.rows + 1):
            if r == skip_row:
                continue
            tr += 1
            tc = 0
            for c in range(1, self.cols + 1):
                if c == skip_col:
                    continue
                tc += 1
                result.set(tr, tc, self.get(r, c))
        return result

    # ------------------------------------------------------------------
    # Determinant (Sarrus for 2×2 and 3×3, cofactor expansion otherwise)
    # ------------------------------------------------------------------

    def det(self) -> float:
        if self.rows == 1:
            return self.get(1, 1)
        if self.rows == 2:
            return self.get(1, 1) * self.get(2, 2) - self.get(1, 2) * self.get(2, 1)
        if self.rows == 3:
            a = self.get(1, 1); b = self.get(1, 2); c = self.get(1, 3)
            d = self.get(2, 1); e = self.get(2, 2); f = self.get(2, 3)
            g = self.get(3, 1); h = self.get(3, 2); i = self.get(3, 3)
            return a*e*i + b*f*g + c*d*h - g*e*c - h*f*a - i*d*b
        # General cofactor expansion along first row
        total = 0.0
        for j in range(1, self.cols + 1):
            total += (-1.0) ** (1 + j) * self.get(1, j) * self.submatrix(1, j).det()
        return total