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

## Imperfect loss records

When erased output cells are replaced by unmarked maximally mixed qubits, the receiver may have only a calibrated classical report or a nonorthogonal quantum record of their locations. For a potential parity support $`S`$, let $`\tau=\sum_R\pi_R\sigma_R`$ be the average record and $`A_S=\sum_{R\supseteq S}\pi_R\sigma_R`$ the substate for survival of all its cells. Define $`L_S`$ by $`(\tau L_S+L_S\tau)/2=A_S`$ on the support of $`\tau`$. The same exact cover and noisy Pauli-path optimization holds, with terminal weight $`w(S)=\mathrm{Tr}(A_{S}L_{S})`$. Measuring the parity and the record observable gives an unbiased estimator for every input; the matching minimax copy cost allows arbitrary collective terminal measurements.

For classical reports, $`w(S)=\mathbb E[\Pr(S\subseteq R\mid Y)^2]`$. Perfect flags recover the survival probability; no flags give its square. With independent noncommuting quantum records there is a qualitatively different resource tradeoff.

| Terminal record on an independently surviving support of size $`m`$ | Information weight |
| --- | --- |
| Perfect survival flags | $`\eta^m`$ |
| No report | $`\eta^{2m}`$ |
| Separate adaptive record measurements | $`w_1^m`$ |
| Collective measurement of noncommuting records | $`w_m=\Theta(\kappa^m/\sqrt m)`$ |

The last law is for a fixed positive survival rate and fixed finite-dimensional record states, with $`\kappa\gt w_1`$. For survival rate one half and record states $`|0\rangle`$ (survived) and $`|+\rangle`$ (lost), $`w_1=3/8`$, $`w_2=7/48`$ and $`\kappa=(1+1/\sqrt2)/4`$. A streaming symmetric-sector receiver for these pure records needs only logarithmic retained coherent width. With noisy gates of squared retention $`2/5`$, separate record readout favors maximal parity compression, while collective readout without gates already reaches the best exponential information rate. All attempts and the supplied quantum records count. These are results for the unmarked replacement interface, not for loss that is independently visible or for noisy gates in the record receiver.

## How much quantum memory does record readout need?

For $`m`$ independent, identically calibrated noncommuting qubit records, a [one-pass receiver](science/07-streaming-record-memory.md) needs **$`\Theta(\sqrt m)`$ coherent levels** between arrivals to retain any fixed fraction strictly between zero and one of the collective information. Exact attainment requires $`\Theta(m)`$ levels. This includes mixed records and allows unlimited classical storage. The receiver finishes reading the records before it can access the data.

The receiver adds one spin at a time and keeps a band of Hamming weights centered on the counts that contribute most to the signal. The spin labels can be stored classically. For a memory of $`D=o(\sqrt m)`$ levels, the fraction of information retained by the best receiver is $`\exp[-\Theta(m/D^2)]`$. Even if the memory grows too slowly to keep a fixed fraction, any growth to infinity suffices to recover the limiting exponential rate.

## Weak sign parity at one endpoint

The [Temporal-Parity-Memory](https://github.com/GoGoKo699/Temporal-Parity-Memory) companion starts with fresh $`|+\rangle`$ probes and applies a signed $`Z`$ rotation of known magnitude $`\theta`$ at each cell. The parameter is the bias of the product of the signs. After nearest-neighbor gates, an input-independent erasure leaves only one endpoint. That endpoint supplies the sole measurement record on every attempted block.

| Line and pair layers | Fixed non-Clifford sweep | Matched Clifford optimum | Unrestricted joint readout near $`\theta=0`$ |
| --- | --- | --- | --- |
| Three cells, two layers | $`\sin^4\theta/4`$ | $`\sin^6\theta`$ | $`(3/4)\theta^4+O(\theta^6)`$ |
| Five cells, four layers | $`\sin^8\theta/4`$ | $`\sin^{10}\theta`$ | $`(5/8)\theta^6+O(\theta^8)`$ |

These are Fisher informations per attempted block at zero parity bias. On five cells the four-layer endpoint optimum is $`\Theta(\theta^8)`$. The circuit improves the Clifford order, and the converse shows a two-power loss against joint readout. The [weak-parity proof](science/04-weak-parity-endpoint.md) gives the circuits, converse and full-system calculation.

## Read the science

- [Terminal erasure](science/01-terminal-erasure.md) proves the light-cone cover theorem and builds the matching CNOT circuit.
- [Noisy circuits](science/02-noisy-circuits.md) proves the Pauli-path optimum and identifies when gate noise makes compression costly.
- [Estimation](science/03-estimation.md) derives the uniform copy law and explains why joint survivor readout cannot improve it.
- [Weak sign parity at one endpoint](science/04-weak-parity-endpoint.md) gives the two- and four-layer circuits and proves the four-layer five-cell endpoint exponent.
- [Imperfect erasure records](science/05-imperfect-erasure-records.md) gives the exact cover and noisy-path law with classical or quantum records and the matching finite-confidence estimation bound.
- [Collective record readout](science/06-collective-record-readout.md) establishes the sharp independent-record law, the streaming receiver and its gate-scheduling consequence.
- [Streaming record memory](science/07-streaming-record-memory.md) proves the cost of exact and approximate collective information and constructs a receiver for mixed records.
- [Related work](references/RELATED_WORK.md) connects the model with atom-loss readout, shallow shadows and Pauli-path methods.

## Learn the project

Start with the [Watrous bridge](learning/WATROUS_BRIDGE.md) for partial trace, channels, and statistical distinguishability. Use the [30 milestones](learning/MILESTONES.md) to move from these tools to the circuit construction and converse.

## Reproduce the finite checks

With Python and NumPy installed, run `python3 verification/check_frontier.py`, `python3 verification/verify_endpoint_parity.py`, `python3 verification/check_imperfect_flags.py`, and `python3 verification/check_streaming_memory.py`. The [verification guide](verification/README.md) describes the support, noise, endpoint Fisher information, imperfect-record, and streaming checks.

## Scope

The cover and noise results concern estimating the expectation of one specified Pauli parity from consumed input copies. The weak-sign result concerns the specified fresh-probe ensemble and a known rotation angle. The original perfect flags are input-independent and revealed at the end of preprocessing. The imperfect-record extension instead supplies unmarked maximally mixed replacements and a calibrated, possibly quantum, survivor-dependent record with independent data and flag states conditional on the survivor set. In-circuit noise is modeled separately on the encoded register as a composition of known Pauli-diagonal maps. Reliable early measurements, reset, spare qubits, and loss during gates change the available controls or the channel.

## Exact streaming memory is set by the spectrum

For a pure survival record in any finite dimension, the exact streaming memory equals the number of distinct length-(m−1) products of occupied eigenvalues of the average record. Equal spacings of the logarithms can lower a polynomial memory cost to a linear one.

[Proof and scope](science/record-spectrum.md) · [Reproduce the calculation](verification/README.md#record-spectrum)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
