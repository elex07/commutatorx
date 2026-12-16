# Changelog

## 0.0.1 - first release
- `Operator` class with composition (`A * B`), sums, scalars and `commutator()`.
- Position-space operators: `x`, `p`, `KE`, `PE`, `H`, `F`, with symbolic hbar and m.
- Commutators evaluated on an arbitrary wavefunction psi(x), not a single test function.
- `explain_commutator()` gives a step-by-step derivation as text or LaTeX.
- Command line tool: `commutatorx x p`.
- Known limits: 1D only; the product rule is applied by SymPy and is not shown as a separate step.
