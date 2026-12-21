# Changelog

All notable changes are listed here, newest first. Earlier functionality stays
available in later releases.

## 0.0.2
### Added
- Derivations show the product rule as its own step.
- `Derivation.__str__`, so `print(derivation)` shows the text form.
- CLI: `--version`, `--format {text,latex}` (`--latex` still works), and clear
  error messages for unknown operators and invalid potentials.
- Tests for operator algebra (Jacobi identity, anticommutator, kinetic energy),
  derivations, the command line, and the examples in the documentation.
- Documentation: Concepts, Usage and Custom operators pages, and an example notebook.
- Continuous integration on Python 3.9 to 3.13, a packaging check and a docs build.
- Issue templates and contribution guide.
- Type information marker (`py.typed`).

### Changed
- Momentum now keeps derivatives unevaluated until a derivation evaluates them.
  Results from `commutes` are unchanged.
- The version number is defined in one place, `commutatorx.__version__`.
- License metadata uses the SPDX form (`MIT`).
- The `--potential` option accepts only expressions in `x` (and `m`, `hbar`).

## 0.0.1
- `Operator` class with composition, sums, scalars and `commutator()`.
- Position-space operators `x`, `p`, `KE`, `PE`, `H`, `F`, with symbolic hbar and m.
- Commutators evaluated on an arbitrary wavefunction psi(x).
- `explain_commutator()` with text and LaTeX output.
- Command line tool: `commutatorx x p`.
