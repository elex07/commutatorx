# Custom operators and potentials

## A different potential

`build_operators` accepts any SymPy expression in `x`. Symbols such as `omega` can
appear in the potential.

```python
import sympy as sp
from commutatorx import build_operators, commutes, explain_commutator, m, x

omega = sp.symbols("omega", positive=True)
ops = build_operators(V=sp.Rational(1, 2) * m * omega**2 * x**2)

print(commutes(ops["H"], ops["p"]))
print(explain_commutator(ops["H"], ops["x"]).text())
```

## Your own operator

An operator is a function from an expression to an expression, plus a name.

```python
from commutatorx import Operator, build_operators, commutes, x

ops = build_operators()
x_squared = Operator(lambda f: x**2 * f, "x2")

print(commutes(x_squared, ops["p"]))     # (2*I*hbar*x*psi(x), False)
```

## Combining operators

```python
from commutatorx import build_operators, commutes, psi

ops = build_operators()
p, x_op = ops["p"], ops["x"]

p_squared = (p * p).named("p2")          # composition
shifted = (x_op + 3 * p).named("x+3p")   # sums and scalars
print(commutes(p_squared, x_op))
print(commutes(shifted, p))
print(x_op.anticommutator(p)(psi).doit())
```

## Keep derivatives unevaluated

Write operators that differentiate with `sympy.Derivative(f, x)` rather than
`sympy.diff(f, x)`. Then the derivation can show the product rule as its own step.
