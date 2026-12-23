# Concepts

## What a commutator tells you

For two operators A and B, the commutator is

```text
[A, B] = AB - BA
```

If it is zero, the order of the operators does not matter and the two observables
are compatible: they can be measured together with arbitrary precision. If it is not
zero, the order matters, and an uncertainty relation links the two quantities. The
Robertson relation says `dA * dB >= |<[A, B]>| / 2`.

## Operators act on functions

In position space, `x` multiplies the wavefunction and `p = -i hbar d/dx`
differentiates it. That difference is why they do not commute: differentiating
`x * psi` produces an extra term from the product rule.

## Why the wavefunction stays arbitrary

True commutation means `[A, B] psi = 0` for **every** valid psi. Checking one
test function can mislead. The kinetic and potential energy operators for
`V = x**2` do not commute, yet their commutator vanishes on `psi = 1/sqrt(x)`:

```python
import sympy as sp
from commutatorx import build_operators, commutes, x

ops = build_operators()
print(commutes(ops["KE"], ops["PE"], x ** sp.Rational(-1, 2)))   # (0, True)
print(commutes(ops["KE"], ops["PE"]))                            # not zero
```

CommutatorX uses an undefined function `psi(x)` by default, so its verdicts are about
the operators themselves.

## What `ratio` means

When the commutator is just a number times psi, as in `[x, p] psi = i hbar psi`,
the derivation reports that number as the operator statement `[x, p] = i hbar`.
When the result is a differential operator, such as `[H, x]`, the result stays as an
expression in psi and its derivatives.
