# CommutatorX

Symbolic quantum operator commutators with step-by-step derivations, built on SymPy.

CommutatorX evaluates `[A, B] = AB - BA` on an **arbitrary wavefunction** psi(x),
so the result holds for every valid wavefunction and not just one test function.
It also writes the derivation out step by step, in plain text or LaTeX.

> Status: early alpha (0.0.1). One dimension only. The API may change.

## Install

```bash
pip install commutatorx
```

## Quick start

```python
from commutatorx import build_operators, commutes, explain_commutator

ops = build_operators()            # default potential V(x) = x**2
result, ok = commutes(ops["x"], ops["p"])
print(result, ok)                  # I*hbar*psi(x)  False

print(explain_commutator(ops["x"], ops["p"]).text())
```

Command line:

```bash
commutatorx x p
commutatorx H x --potential "x**4"
commutatorx x p --latex
commutatorx --list
```

## Operators (1D position space)

| Name | Meaning |
|------|---------|
| `x`  | position |
| `p`  | momentum, -i hbar d/dx |
| `KE` | kinetic energy, p^2 / 2m |
| `PE` | potential energy V(x) |
| `H`  | Hamiltonian, KE + PE |
| `F`  | force, -dV/dx |

`hbar` and `m` are kept symbolic. Build your own operators with
`Operator(lambda f: ..., "name")` and combine them with `A * B`, `A + B` and
`A.commutator(B)`.

## Example results

| Pair | Result |
|------|--------|
| `[x, p]` | `i hbar` |
| `[x, F]` | `0` |
| `[p, PE]` with V = x^2 | `-2 i hbar x` |
| `[H, x]` | `-(hbar^2 / m) d/dx` |
| `[KE, PE]` with constant V | `0` |

## Limits

- One dimension, position representation only.
- SymPy applies the product rule automatically, so it is not shown as its own step.
- Time is a parameter in standard quantum mechanics and is not an operator here.

## Roadmap

3D and angular momentum, ladder operators, Lie algebra closure, symmetry
finding, Heisenberg equations of motion, uncertainty bounds.

## Development

```bash
pip install -e ".[dev]"
pytest
```

## License

MIT
