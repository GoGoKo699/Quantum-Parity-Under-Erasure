# Finite verification

Run the checks from the repository root with Python 3.10 or later and NumPy. The random unitary and input-state checks use fixed seeds.

```sh
python -m pip install numpy
python verification/check_frontier.py
python verification/verify_endpoint_parity.py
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


## Weak sign parity at one endpoint

The [endpoint verifier](verify_endpoint_parity.py) checks the fixed non-Clifford sweep on three and five cells against the matched Clifford circuits and unrestricted joint readout. Its Fisher information is for one attempted block at zero parity bias. The exact sweep values are $`\sin^4\theta/4`$ and $`\sin^8\theta/4`$. The five-cell Clifford value is $`\sin^{10}\theta`$, while unrestricted readout starts at $`(5/8)\theta^6`$. The [proof](../science/04-weak-parity-endpoint.md) establishes the universal depth-four endpoint upper bound.
