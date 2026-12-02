# Quantum Parity Under Erasure

How much can a shallow circuit protect a many-body parity measurement from qubit loss? Given independent copies of an arbitrary state, apply gates before the loss, then read out the survivors and the location of every erasure. The circuit is restricted to the existing cells, without reset or intermediate measurement.

For a fixed schedule, the optimum is the largest probability of joint survival of a set of output cells whose backward light cones cover the input. This is the exact per-shot quantum Fisher information for a family that isolates the parity signal. The same circuit gives an unbiased parity estimator for arbitrary input states. Its worst-case preparation count is proportional to the inverse of the optimal information, at fixed accuracy and confidence.

| Setting | Optimal information per preparation |
| --- | --- |
| Fixed schedule with any input-independent terminal erasure law | $`p_*=\max_{S:\,B(S)=[n]}\Pr(S\subseteq R)`$ |
| $`n`$ cells on a line, depth $`d\ge1`$, independent survival $`\eta`$ | $`p_*=\eta^{\lceil n/(2d)\rceil}`$ |
| Same line with no two-qubit gates | $`p_*=\eta^n`$ |

Here $`R`$ is the set of surviving cells and $`B(S)`$ is the union of the backward cones of the output cells in $`S`$. For the line, tile the input into blocks of at most $`2d`$ cells. Inward CNOT sweeps collect each block's parity into one output cell. Read those cells when they all survive, multiply their signs, and rescale by their joint survival probability. Count every preparation, including the runs where a required cell is lost.

When noise is Pauli-diagonal between layers, the optimum is the best single Pauli path, weighted by its squared attenuation and terminal survival. A Clifford circuit attains it. On the line, suppose every applied two-qubit gate has depolarizing shrinkage $`\lambda`$ on traceless operators and idle cells are noiseless. Compress fully to the smallest cover when $`\lambda^2\gt\eta`$ and use direct readout when $`\lambda^2\lt\eta`$. At equality, every achievable final support size gives the same optimum.

## Read the science

- [Terminal erasure](science/01-terminal-erasure.md) proves the light-cone cover theorem and builds the matching CNOT circuit.
- [Noisy circuits](science/02-noisy-circuits.md) proves the Pauli-path optimum and identifies when gate noise makes compression costly.
- [Estimation](science/03-estimation.md) derives the uniform copy law and explains why joint survivor readout cannot improve it.
- [Related work](references/RELATED_WORK.md) connects the model with atom-loss readout, shallow shadows and Pauli-path methods.

## Learn the project

Start with the [Watrous bridge](learning/WATROUS_BRIDGE.md) for partial trace, channels, and statistical distinguishability. Use the [30 milestones](learning/MILESTONES.md) to move from these tools to the circuit construction and converse.

## Reproduce the finite checks

With Python and NumPy installed, run `python3 verification/check_frontier.py`. The [verification guide](verification/README.md) lists the exhaustive support and noisy channel comparisons and their expected outputs.

## Scope

The result concerns estimating the expectation of one specified Pauli parity from consumed input copies. Loss flags are input-independent and revealed at the end of preprocessing. In-circuit noise is modeled separately on the encoded register as a composition of known Pauli-diagonal maps. Reliable early measurements, reset, spare qubits, and loss during gates change the available controls or the channel.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
