# CommutatorX

[![PyPI](https://img.shields.io/pypi/v/commutatorx)](https://pypi.org/project/commutatorx/)
[![Python](https://img.shields.io/pypi/pyversions/commutatorx)](https://pypi.org/project/commutatorx/)
[![License](https://img.shields.io/pypi/l/commutatorx)](https://github.com/elex07/commutatorx/blob/main/LICENSE)
[![CI](https://github.com/elex07/commutatorx/actions/workflows/ci.yml/badge.svg)](https://github.com/elex07/commutatorx/actions/workflows/ci.yml)

Symbolic quantum operator commutators with step-by-step derivations, built on SymPy.

CommutatorX evaluates `[A, B] = AB - BA` on an **arbitrary wavefunction** psi(x), so a
result holds for every valid wavefunction and not just for one test function. It also
writes the working out line by line, as plain text or LaTeX, so you can see *why* a
commutator comes out the way it does.

> Status: early alpha. One dimension for now. The API may still change.

## Install

```bash
pip install commutatorx
```

## Quick start

```python
from commutatorx import build_operators, commutes, explain_commutator

ops = build_operators()            # default potential V(x) = x**2
result, ok = commutes(ops["x"], ops["p"])
print(result, ok)                  # I*hbar*psi(x) False

print(explain_commutator(ops["x"], ops["p"]))
```

From the command line:

```bash
commutatorx x p
commutatorx H x --potential "x**4"
commutatorx x p --format latex
commutatorx --list
commutatorx --version
```

## What you can do

| Capability | Status |
|------------|--------|
| Commutators and anticommutators on an arbitrary wavefunction | Available |
| 1D position-space operators: `x`, `p`, `KE`, `PE`, `H`, `F` | Available |
| Step-by-step derivations, including the product rule (text and LaTeX) | Available |
| Your own operators and potentials | Available |
| Command line tool | Available |
| 3D operators and angular momentum | Planned |
| Ladder operators and the harmonic oscillator | Planned |
| Uncertainty relations (Robertson bound) | Planned |
| Hermiticity and Jacobi checks, commutator tables | Planned |
| Lie algebra closure and structure constants | Planned |
| Symmetry and conserved-quantity finder | Planned |
| Heisenberg equations of motion, BCH expansions | Planned |
| Matrix mode, spin and Pauli systems, whole-system reports | Planned |

## Operators (1D position space)

| Name | Meaning |
|------|---------|
| `x`  | position |
| `p`  | momentum, `-i hbar d/dx` |
| `KE` | kinetic energy, `p^2 / 2m` |
| `PE` | potential energy `V(x)` |
| `H`  | Hamiltonian, `KE + PE` |
| `F`  | force, `-dV/dx` |

`hbar` and `m` stay symbolic, so results show them explicitly.

## Reading a derivation

```text
[x,p] acting on psi(x)

1. Apply p to psi
   ppsi =
           d
      -ⅈ⋅h̅⋅──(ψ(x))
           dx
2. Apply x to that
   xppsi =
             d
      -ⅈ⋅h̅⋅x⋅──(ψ(x))
             dx
3. Apply x to psi
   xpsi = x⋅ψ(x)
4. Apply p to that
   pxpsi =
           d
      -ⅈ⋅h̅⋅──(x⋅ψ(x))
           dx
5. Evaluate the derivatives (product rule)
   pxpsi =
           ⎛  d              ⎞
      -ⅈ⋅h̅⋅⎜x⋅──(ψ(x)) + ψ(x)⎟
           ⎝  dx             ⎠
6. Subtract
   [x,p]psi =
              d              ⎛  d              ⎞
      - ⅈ⋅h̅⋅x⋅──(ψ(x)) + ⅈ⋅h̅⋅⎜x⋅──(ψ(x)) + ψ(x)⎟
              dx             ⎝  dx             ⎠
7. Expand and cancel
   [x,p]psi = ⅈ⋅h̅⋅ψ(x)

Result: [x,p] = ⅈ⋅h̅
-> DO NOT commute
```

Use `.latex()` on a derivation for an `align*` block you can paste into a paper.

## Your own operators and potentials

```python
import sympy as sp
from commutatorx import Operator, build_operators, commutes, m, x

omega = sp.symbols("omega", positive=True)
ops = build_operators(V=sp.Rational(1, 2) * m * omega**2 * x**2)
print(commutes(ops["H"], ops["p"]))     # (I*hbar*m*omega**2*x*psi(x), False)

x_squared = Operator(lambda f: x**2 * f, "x2")
print(commutes(x_squared, ops["p"]))    # (2*I*hbar*x*psi(x), False)
```

Operators combine with `A * B` (composition), `A + B`, `A - B`, scalars, and
`A.commutator(B)` / `A.anticommutator(B)`.

## Example results

| Pair | Result |
|------|--------|
| `[x, p]` | `i hbar` |
| `[x, F]` | `0` (both are multiplication operators) |
| `[p, PE]` with V = x^2 | `-2 i hbar x` |
| `[H, x]` | `-(hbar^2 / m) d/dx` |
| `[KE, PE]` with constant V | `0` |

## Limits

- One dimension, position representation only.
- Time is a parameter in standard quantum mechanics and is not an operator here.
- Composite operators such as `KE` and `H` evaluate their second derivatives in a single step.
- A "commute" verdict is exact for an arbitrary psi(x), but passing your own test
  function only shows that the commutator vanishes on that function.

## Documentation

- [Concepts](https://github.com/elex07/commutatorx/blob/main/docs/concepts.md): what a commutator means and why arbitrary psi matters
- [Usage](https://github.com/elex07/commutatorx/blob/main/docs/usage.md): the Python API and the command line
- [Custom operators](https://github.com/elex07/commutatorx/blob/main/docs/custom-operators.md): build your own
- [Changelog](https://github.com/elex07/commutatorx/blob/main/CHANGELOG.md) and [Contributing](https://github.com/elex07/commutatorx/blob/main/CONTRIBUTING.md)

## License

MIT
