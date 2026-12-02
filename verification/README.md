# Finite verification

Run the checks from the repository root with Python 3.10 or later and NumPy. The random unitary and input-state checks use fixed seeds.

```sh
python -m pip install numpy
python verification/check_frontier.py
```

- **Terminal erasure.** For every matching schedule on paths of one to six cells and depth zero to three, enumerate the reachable Pauli supports in forward time. Compare them with the sets whose backward cones cover the path. The smallest support over all schedules agrees with the [line formula](../science/01-terminal-erasure.md).
- **Noisy gates.** On a three-cell alternating schedule, compute the [Pauli-path optimum](../science/02-noisy-circuits.md) for depolarizing gate noise and unequal independent survival rates. Compare it with 120 sampled circuits of arbitrary two-qubit unitaries.
- **Correlated flags.** Enumerate all compatible paths on the three-cell schedule with anisotropic Pauli noise and correlated terminal flags. Compile a maximizing path into Clifford gates. Simulate each noise channel as a random-unitary mixture and trace out the lost cells separately for each flag. Verify the resulting Fisher information and test the calibrated score mean on a seeded pure input state.

The reference run used NumPy 2.3.5.

```text
Matching schedules checked: 3180
Noisy three-cell optimum: 0.375469572887
Largest value among 120 non-Clifford circuits: 0.289800806624
Anisotropic-noise paths enumerated: 3249
Compiled QFI with correlated terminal flags: 0.413489188477
Absolute parity-score bias in the direct simulation: 4.44e-16
```
