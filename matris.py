import re
from abc import ABC, abstractmethod
def _is_int(x):
    return isinstance(x, int) and not isinstance(x, bool)
class AlgebraicElement(ABC):
    @abstractmethod
    def __add__(self, other):
        pass
    @abstractmethod
    def __mul__(self, other):
        pass
    @abstractmethod
    def __neg__(self):
        pass
    def __sub__(self, other):
        return self + (-other)
class Integer(AlgebraicElement):
    def __init__(self, value: int):
        if not _is_int(value):
            raise TypeError("value must be an int")
        self.__value = value
    @property
    def value(self):
        return self.__value
    @classmethod
    def from_string(cls, text: str):
        if not isinstance(text, str):
            raise TypeError("text must be a str")
        if not re.fullmatch(r"[+-]?[0-9]+", text):
            raise ValueError(f"invalid integer string: {text!r}")
        return cls(int(text))
    def __add__(self, other):
        if isinstance(other, Integer):
            return Integer(self.value + other.value)
        if isinstance(other, Complex):
            return Complex(self.value + other.real, other.imag)
        if isinstance(other, Matrix):
            return other + self
        raise TypeError(f"unsupported operand: {type(other).__name__}")
    def __mul__(self, other):
        if isinstance(other, Integer):
            return Integer(self.value * other.value)
        if isinstance(other, Complex):
            return Complex(self.value * other.real, self.value * other.imag)
        if isinstance(other, Matrix):
            return other * self
        raise TypeError(f"unsupported operand: {type(other).__name__}")
    def __neg__(self):
        return Integer(-self.value)
    def __eq__(self, other):
        if isinstance(other, Integer):
            return self.value == other.value
        if isinstance(other, Complex):
            return other.imag == 0 and other.real == self.value
        return NotImplemented
    def __hash__(self):
        return hash((self.value, 0))
    def __repr__(self):
        return f"Integer({self.value})"
class Complex(AlgebraicElement):
    def __init__(self, real: int, imag: int):
        if not _is_int(real) or not _is_int(imag):
            raise TypeError("real and imag must be int")
        self.__real = real
        self.__imag = imag
    @property
    def real(self):
        return self.__real
    @property
    def imag(self):
        return self.__imag
    @classmethod
    def from_string(cls, text: str):
        if not isinstance(text, str):
            raise TypeError("text must be a str")
        match = re.fullmatch(r"([+-]?[0-9]+)([+-][0-9]+)i", text)
        if match is None:
            raise ValueError(f"invalid complex string: {text!r}")
        return cls(int(match.group(1)), int(match.group(2)))
    def __add__(self, other):
        if isinstance(other, Integer):
            return Complex(self.real + other.value, self.imag)
        if isinstance(other, Complex):
            return Complex(self.real + other.real, self.imag + other.imag)
        if isinstance(other, Matrix):
            return other + self
        raise TypeError(f"unsupported operand: {type(other).__name__}")
    def __mul__(self, other):
        if isinstance(other, Integer):
            return Complex(self.real * other.value, self.imag * other.value)
        if isinstance(other, Complex):
            a, b, c, d = self.real, self.imag, other.real, other.imag
            return Complex(a * c - b * d, a * d + b * c)
        if isinstance(other, Matrix):
            return other * self
        raise TypeError(f"unsupported operand: {type(other).__name__}")
    def __neg__(self):
        return Complex(-self.real, -self.imag)
    def __eq__(self, other):
        if isinstance(other, Integer):
            return self.imag == 0 and self.real == other.value
        if isinstance(other, Complex):
            return self.real == other.real and self.imag == other.imag
        return NotImplemented
    def __hash__(self):
        return hash((self.real, self.imag))
    def __repr__(self):
        return f"Complex({self.real}, {self.imag})"
class Matrix(AlgebraicElement):
    def __init__(self, rows: int, cols: int, elements: list):
        if not _is_int(rows) or not _is_int(cols):
            raise TypeError("rows and cols must be int")
        if rows <= 0 or cols <= 0:
            raise ValueError("rows and cols must be positive")
        if not isinstance(elements, (list, tuple)):
            raise TypeError("elements must be a list")
        if len(elements) != rows * cols:
            raise ValueError("len(elements) must equal rows * cols")
        if not all(isinstance(e, (Integer, Complex)) for e in elements):
            raise TypeError("elements must be Integer or Complex")
        self.__rows = rows
        self.__cols = cols
        self.__elements = tuple(elements)
    @property
    def rows(self):
        return self.__rows
    @property
    def cols(self):
        return self.__cols
    @property
    def elements(self):
        return self.__elements
    @staticmethod
    def _check(matrix):
        if not isinstance(matrix, Matrix):
            raise TypeError("matrix must be a Matrix instance")
    @staticmethod
    def _all(matrix, predicate):
        return all(
            predicate(k // matrix.cols, k % matrix.cols, e)
            for k, e in enumerate(matrix.elements)
        )
    @staticmethod
    def make_unit_matrix(n):
        if not _is_int(n):
            raise TypeError("n must be int")
        if n <= 0:
            raise ValueError("n must be positive")
        elements = [Integer(1 if i == j else 0) for i in range(n) for j in 
range(n)]
        return Matrix(n, n, elements)
    @staticmethod
    def get_ith_row(matrix, i):
        Matrix._check(matrix)
        if not _is_int(i):
            raise TypeError("index must be int")
        if not 0 <= i < matrix.rows:
            raise IndexError("row index out of range")
        return list(matrix.elements[i * matrix.cols:(i + 1) * matrix.cols])
    @staticmethod
    def get_ith_col(matrix, j):
        Matrix._check(matrix)
        if not _is_int(j):
            raise TypeError("index must be int")
        if not 0 <= j < matrix.cols:
            raise IndexError("column index out of range")
        return list(matrix.elements[j::matrix.cols])
    @staticmethod
    def is_zero_matrix(matrix):
        Matrix._check(matrix)
        return Matrix._all(matrix, lambda i, j, e: e == Integer(0))
    @staticmethod
    def is_unit_matrix(matrix):
        Matrix._check(matrix)
        if matrix.rows != matrix.cols:
            return False
        return Matrix._all(matrix, lambda i, j, e: e == Integer(1 if i == j else 
0))
    @staticmethod
    def is_top_triangular_matrix(matrix):
        Matrix._check(matrix)
        if matrix.rows != matrix.cols:
            return False
        return Matrix._all(matrix, lambda i, j, e: i <= j or e == Integer(0))
    @staticmethod
    def is_bottom_triangular_matrix(matrix):
        Matrix._check(matrix)
        if matrix.rows != matrix.cols:
            return False
        return Matrix._all(matrix, lambda i, j, e: i >= j or e == Integer(0))
    @classmethod
    def make_matrix_from_string(cls, elements: str):
        if not isinstance(elements, str):
            raise TypeError("elements must be a str")
        if not elements.strip():
            raise ValueError("empty string")
        table = [row.split() for row in elements.strip().split(";")]
        if any(len(row) == 0 for row in table):
            raise ValueError("empty row")
        width = len(table[0])
        if any(len(row) != width for row in table):
            raise ValueError("rows have different lengths")
        parsed = []
        for row in table:
            for token in row:
                if token.endswith("i"):
                    parsed.append(Complex.from_string(token))
                else:
                    parsed.append(Integer.from_string(token))
        return cls(len(table), width, parsed)
    def __eq__(self, other):
        if not isinstance(other, Matrix):
            return NotImplemented
        return (
            self.rows == other.rows
            and self.cols == other.cols
            and self.elements == other.elements
        )
    def __hash__(self):
        return hash((self.rows, self.cols, self.elements))
    def __add__(self, other):
        if isinstance(other, Matrix):
            if (self.rows, self.cols) != (other.rows, other.cols):
                raise ValueError("matrix dimensions must match")
            return Matrix(
                self.rows, self.cols,
                [a + b for a, b in zip(self.elements, other.elements)],
            )
        if isinstance(other, (Integer, Complex)):
            return Matrix(self.rows, self.cols, [a + other for a in 
self.elements])
        raise TypeError(f"unsupported operand: {type(other).__name__}")
    def __mul__(self, other):
        if isinstance(other, Matrix):
            if self.cols != other.rows:
                raise ValueError("incompatible dimensions for multiplication")
            result = []
            for i in range(self.rows):
                row = Matrix.get_ith_row(self, i)
                for j in range(other.cols):
                    col = Matrix.get_ith_col(other, j)
                    total = row[0] * col[0]
                    for a, b in zip(row[1:], col[1:]):
                        total = total + a * b
                    result.append(total)
            return Matrix(self.rows, other.cols, result)
        if isinstance(other, (Integer, Complex)):
            return Matrix(self.rows, self.cols, [a * other for a in 
self.elements])
        raise TypeError(f"unsupported operand: {type(other).__name__}")
    def __neg__(self):
        return Matrix(self.rows, self.cols, [-a for a in self.elements])
    def __repr__(self):
        rows = [
            list(self.elements[i * self.cols:(i + 1) * self.cols])
            for i in range(self.rows)
        ]
        return f"Matrix({rows})"
def multiply(a, b):
    return a * b