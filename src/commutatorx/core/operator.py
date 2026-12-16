"""A small operator algebra acting on symbolic functions."""

from __future__ import annotations

from typing import Callable


class Operator:
    """A linear operator defined by how it acts on a function.

    Supports sums, differences, scalar multiples and composition:
    ``(A * B)(f) == A(B(f))``.
    """

    def __init__(self, action: Callable, name: str):
        self.action = action
        self.name = name

    def __call__(self, f):
        return self.action(f)

    def named(self, name: str) -> "Operator":
        """Return the same operator under a new name."""
        return Operator(self.action, name)

    def __add__(self, other: "Operator") -> "Operator":
        return Operator(lambda f: self(f) + other(f),
                        f"({self.name}+{other.name})")

    def __sub__(self, other: "Operator") -> "Operator":
        return Operator(lambda f: self(f) - other(f),
                        f"({self.name}-{other.name})")

    def __neg__(self) -> "Operator":
        return Operator(lambda f: -self(f), f"-{self.name}")

    def __mul__(self, other):
        if isinstance(other, Operator):  # composition
            return Operator(lambda f: self(other(f)),
                            f"{self.name}{other.name}")
        return Operator(lambda f: other * self(f), f"{other}*{self.name}")

    def __rmul__(self, c):
        return Operator(lambda f: c * self(f), f"{c}*{self.name}")

    def commutator(self, other: "Operator") -> "Operator":
        """[self, other] = self*other - other*self."""
        return Operator(lambda f: self(other(f)) - other(self(f)),
                        f"[{self.name},{other.name}]")

    def anticommutator(self, other: "Operator") -> "Operator":
        """{self, other} = self*other + other*self."""
        return Operator(lambda f: self(other(f)) + other(self(f)),
                        f"{{{self.name},{other.name}}}")

    def __repr__(self) -> str:
        return f"Operator({self.name})"
