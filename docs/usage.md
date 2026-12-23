# Usage

## Install

```bash
pip install commutatorx
```

## Python API

```python
from commutatorx import build_operators, commutes, explain_commutator

ops = build_operators()                     # operators for V(x) = x**2
result, ok = commutes(ops["x"], ops["p"])   # [x, p] psi
print(result, ok)

d = explain_commutator(ops["H"], ops["x"])
print(d.text())                             # step-by-step, plain text
print(d.latex())                            # an align* block for LaTeX
print(d.commutes, d.ratio)                  # verdict, and the operator form if any
```

| Function | What it does |
|----------|--------------|
| `build_operators(V=None)` | Dictionary of named operators for the potential `V(x)` |
| `commutes(A, B, f=psi)` | Returns `([A, B] f, True/False)` |
| `explain_commutator(A, B, f=psi)` | Returns a `Derivation` with every step |
| `Operator(action, name)` | Build your own operator |

A `Derivation` has `.steps`, `.result`, `.ratio`, `.commutes`, `.text()` and `.latex()`.

## Command line

```bash
commutatorx x p                          # plain-text derivation
commutatorx H x --potential "x**4"       # choose the potential
commutatorx x p --format latex           # LaTeX (--latex is a shortcut)
commutatorx --list                       # available operators
commutatorx --version
```

The `--potential` option accepts expressions in `x` only, such as `x**2`, `x^4` or
`exp(x)`. Anything else is rejected with a short message.

## Reading a derivation

1. Apply the second operator to psi, then the first operator to that.
2. Apply the first operator to psi, then the second operator to that.
3. If a derivative of a product appears, an extra step evaluates it with the product rule.
4. Subtract the two results, then expand and cancel.
5. The final line states the commutator and whether the operators commute.
