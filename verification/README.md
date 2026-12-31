# Finite verification

Run the checks from the repository root with Python 3.10 or later and NumPy. The random unitary and input-state checks use fixed seeds.

```sh
python -m pip install numpy
python verification/check_frontier.py
python verification/verify_endpoint_parity.py
python verification/check_imperfect_flags.py
python verification/check_streaming_memory.py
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

## Imperfect classical and quantum records

The [imperfect-record checker](check_imperfect_flags.py) compares the Pauli-diagonal information identity with the direct symmetric-logarithmic-derivative computation for 20 seeded random three-cell circuit instances with correlated three-dimensional quantum records. It tests the score's mean and second moment on 20 independently generated arbitrary mixed input density matrices. For independent binary pure records it checks the full record observable against its compression to the symmetric Dicke subspace for one to six sites, including the exact values $`w_1=3/8`$, $`w_2=7/48`$, and $`\kappa=(1+1/\sqrt2)/4`$.

```text
20 random pair-gate QFI tests and 20 all-state score tests passed
1 0.375 1.0
2 0.14583333333333343 1.0370370370370376
Full and symmetric-record SLD agree, κ= 0.4267766952966369
```

The checker further validates 32 exact finite spectral identities for mixed noncommuting records, the three classical flag limits, the streaming accepted Dicke map against the full symmetric projection for two to seven records, and the optimal support choices 10 (local) and 40 (collective) in the finite 40-cell depth-two example.

The numerical columns are support size, collective weight, and ratio to the optimum obtained by separately measuring each flag. The universal upper bounds, finite-confidence result, asymptotic prefactor and streaming resource count are analytical, not inferred from the samples. See [imperfect records](../science/05-imperfect-erasure-records.md) and [collective readout](../science/06-collective-record-readout.md).

## Streaming records

The [streaming checker](check_streaming_memory.py) builds the full tensor-product record observable and measures each prefix spin using swap matrices. It also evaluates the restricted spectral sum by a separate recursion over two classical counts. The cross moment $`S`$ agrees in both calculations. With half-width one, the score second moment $`Q`$ is strictly larger than $`S`$. Without any restriction both recover the collective weight $`w`$. The fraction shown is the guarantee $`S^2/(Qw)`$ for this particular receiver.

```text
Tilted mean = 0.3060023094
m=4 w=0.0096730727 S=0.0036163330 Q=0.0052869317 fraction>=0.255722 rank=8
m=5 w=0.0030478144 S=0.0009908676 Q=0.0015797389 fraction>=0.203919 rank=8
m=6 w=0.0009615928 S=0.0002501607 Q=0.0004482980 fraction>=0.145171 rank=15
```

For the [mixed example](../science/07-streaming-record-memory.md#which-moments-matter) the last column is the rank of the linear system imposing all suffix-block commutators at a balanced cut. The nullspace has dimension one, as required for scalar prefix effects. The checker also finds a larger nullspace for a commuting pair and verifies the symmetric support rank for a pure survival state. These small instances check the calculations. The resource bounds follow from the [streaming proof](../science/07-streaming-record-memory.md).

## record-spectrum

[Proof](../science/record-spectrum.md) · [Script](check_record_spectrum.py)

Three copies, equal survival amplitudes and diagonal spectra proportional to (1,2,4) and (1,2,5). Build the ungrouped 27-dimensional score as an exact rational matrix. Take ranks of the matrix and its stacked prefix slices directly. This detects product collisions independently of counting their logarithms.

Run with Python 3.11 or later at the repository root, keeping assertions enabled.

```bash
python3 verification/check_record_spectrum.py
```

Expected output follows.

```text
prefix and full ranks (5, 7) (6, 10)
```

Exact score equality only. Small spectral splittings do not imply small approximate memory from this argument.
