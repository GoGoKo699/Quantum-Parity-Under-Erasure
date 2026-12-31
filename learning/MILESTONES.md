# Parity readout learning map

The twelve background milestones connect quantum states and Pauli coordinates to measurement after loss. The eighteen research milestones track the two directions of the argument. The upper bound follows the signal through allowed gates, and the construction turns that same geometric and noise accounting into a circuit and estimator. The [Watrous bridge](WATROUS_BRIDGE.md) identifies the textbook foundations, gives a two-cell example, and connects them to imperfect records, streaming quantum memory and the weak-sign endpoint problem.

## Background and preliminaries

### M01 The state in one shot

**Question.** What is an input cell, and what is an independent preparation?

**Target.** Model a shot as one arbitrary state on an $`n`$-qubit tensor product. Separate the cell index inside a shot from the copy index across shots.

**Dependencies.** No earlier milestones.

**Connection.** An arbitrary within-shot state permits correlations throughout the device. Repetition supplies independent samples without assuming a product state on the cells.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md) · [Watrous §2.1](WATROUS_BRIDGE.md#reading-route).

### M02 Parity as a sign

**Question.** How does a product of binary signs become a quantum observable?

**Target.** Identify $`P=Z^{\otimes n}`$, its two eigenvalues, and its mean $`\mathrm{Tr}(\rho P)`$.

**Dependencies.** M01.

**Connection.** The mean measures the imbalance of even and odd outcomes, so a binary score suffices whenever the original observable reaches the readout.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md) · [Watrous §§2.1, 2.3](WATROUS_BRIDGE.md#reading-route).

### M03 Pauli strings and support

**Question.** Which cells does a Pauli observable occupy?

**Target.** Read a string as a tensor product of one-cell Pauli matrices. Its support is the subset with a nonidentity factor.

**Dependencies.** M01, M02.

**Connection.** The support records precisely which cells must retain a given Pauli contribution.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md) · [Watrous §1.1](WATROUS_BRIDGE.md#reading-route).

### M04 Pauli coordinates

**Question.** How much of an operator lies in each Pauli direction?

**Target.** Use the normalized Hilbert–Schmidt inner product to expand an operator in Pauli strings and recover its squared norm from squared coefficients.

**Dependencies.** M03.

**Connection.** An operator spread over many strings can be assigned a total amount of signal by summing its contributions in quadrature.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md) · [Watrous §1.1](WATROUS_BRIDGE.md#reading-route).

### M05 Unitary preprocessing

**Question.** How does a gate change an observable and its statistics?

**Target.** Translate between state evolution and observable pullback using cyclicity of trace. Verify that conjugation preserves the normalized operator norm.

**Dependencies.** M02, M04.

**Connection.** One can follow the parity forward to the output for information accounting, or pull an output measurement backward to design the circuit.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md) · [Watrous §§1.1, 2.2](WATROUS_BRIDGE.md#reading-route).

### M06 Matching layers

**Question.** What does a single layer of two-cell gates allow?

**Target.** Represent each layer as disjoint pairs, with every unpaired cell carried forward. Count two-cell layers separately from the number of gates.

**Dependencies.** M05.

**Connection.** The matching restriction fixes causal reach. The gate count becomes a second resource once each active gate adds noise.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md).

### M07 Backward cones

**Question.** How far can one chosen output depend on the input?

**Target.** Build a backward cone by including both endpoints whenever the current support reaches a scheduled pair. Extend the construction from one output to a set.

**Dependencies.** M03, M05, M06.

**Connection.** Cone coverage links allowed gates to the possibility of keeping the whole input parity in a few outputs.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md).

### M08 Loss flags and reduced states

**Question.** What data remain after a cell is erased?

**Target.** View the readout as a classical survivor set $`R`$ together with the surviving reduced quantum state. Apply the partial trace to an erased Pauli factor. Compare visible erasure with unmarked maximally mixed replacement and a supplied survivor-dependent record state.

**Dependencies.** M01, M03, M05.

**Connection.** A nonidentity factor on a lost cell makes its Pauli contribution vanish. The flag reveals which contributions could remain.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md) · [Watrous §§1.1, 2.1](WATROUS_BRIDGE.md#reading-route) · [Imperfect records](../science/05-imperfect-erasure-records.md).

### M09 Joint survival probabilities

**Question.** What probability should be assigned to a proposed measurement support?

**Target.** Use $`w(S)=\Pr(S\subseteq R)`$ for all of a set to survive. Derive the product formula for independent losses and recognize what changes for correlated losses.

**Dependencies.** M07, M08.

**Connection.** The complete loss law can distinguish equally large output supports with identical single-cell survival rates. For a classical noisy report, use the conditional probability that the full support survives; its mean square lies between squared unconditional survival and full-flag survival.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md) · [Imperfect records](../science/05-imperfect-erasure-records.md#classical-reports).

### M10 Information in a weak parity signal

**Question.** How can one parameter vary the desired parity while holding the central state simple?

**Target.** Check the positivity of $`2^{-n}(I+\theta P)`$ for $`|\theta|\le1`$, and compute its parity mean. Interpret Fisher information at $`\theta=0`$ as squared local sensitivity. For a nonmaximally mixed fixed record marginal, solve the symmetric logarithmic derivative equation rather than simply using the perturbation as the score.

**Dependencies.** M02, M04, M08.

**Connection.** A maximally mixed central state makes the surviving block information directly calculable. For the fresh-probe sign ensemble, derive the product central state and the full-string derivative separately. Express them in the single-cell excitation basis.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md) · [weak sign parity](../science/04-weak-parity-endpoint.md), · [Watrous §§1.1, 2.1](WATROUS_BRIDGE.md#reading-route) · [Imperfect records](../science/05-imperfect-erasure-records.md#exact-information-for-arbitrary-preprocessing).

### M11 Pauli-diagonal noise

**Question.** How does calibrated noise change one Pauli coordinate?

**Target.** Describe a known unital channel by its signed eigenvalue on each Pauli direction. Relate amplitude attenuation to information attenuation by squaring the eigenvalue.

**Dependencies.** M04, M05, M10.

**Connection.** The Pauli basis lets the proof account for interlayer noise and terminal survival within one optimization.

**Read.** [Noisy circuits](../science/02-noisy-circuits.md) · [Watrous §§2.2, 4.1](WATROUS_BRIDGE.md#reading-route).

### M12 The full readout task

**Question.** Which resources and promises govern the estimation problem?

**Target.** Combine the arbitrary input, matching schedule, calibrated noise, terminal erasure, available survivor measurements, and accuracy and confidence targets. Count every consumed preparation.

**Dependencies.** M01–M11.

**Connection.** This assembles the physical, geometric, and statistical inputs to the measurement theorem, including the role of keeping the erasure flag. Identify which quantum record registers are supplied and retained only at the terminal receiver. They are not clean preprocessing ancillas.

**Read.** [Estimation](../science/03-estimation.md) · [Watrous §§2.2, 2.3, 3.1](WATROUS_BRIDGE.md#reading-route) · [Imperfect records](../science/05-imperfect-erasure-records.md#model-and-record-weights).

## Research results and their connections

### M13 A weighted information identity

**Question.** How does terminal erasure turn Pauli coefficients into Fisher information?

**Target.** Compute the score operator for each survivor block at the maximally mixed center. Sum its squared normalized norm over flags to obtain survival-weighted squared coefficients. Recover the same diagonal form with the weight defined by the symmetric multiplication equation for the quantum record.

**Dependencies.** M04, M08–M10.

**Connection.** This turns an optimization over quantum measurements into a weighted operator calculation.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md) · [Watrous §§1.1, 2.3](WATROUS_BRIDGE.md#reading-route) · [Imperfect records](../science/05-imperfect-erasure-records.md#exact-information-for-arbitrary-preprocessing).

### M14 Zero coefficients outside a cover

**Question.** Why can some Pauli strings never carry information about the full input parity?

**Target.** Pull an output string backward. Show that a missing input cell leaves an identity there and makes its inner product with the original parity zero.

**Dependencies.** M04, M05, M07, M13.

**Connection.** Circuit geometry rules out even output strings that would otherwise have excellent survival probabilities.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md).

### M15 The best-cover upper bound

**Question.** Why does spreading a signal over several eligible strings give no larger local information?

**Target.** Use conservation of squared norm to bound a survival-weighted sum by its largest eligible weight.

**Dependencies.** M04, M09, M13, M14.

**Connection.** The bound permits all scheduled unitaries and arbitrary joint survivor measurements.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md).

### M16 Synthesizing a covering measurement

**Question.** How can a chosen cover be reached with CNOT gates?

**Target.** Start from the output parity and choose gates in reverse layer order. Use CNOT to add a missing endpoint of a reached pair, then reverse the pullback description to obtain an implementable circuit.

**Dependencies.** M05–M07, M14.

**Connection.** Every eligible cover can carry the entire parity signal in one output Pauli string.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md).

### M17 Exact optimum with correlated loss

**Question.** Why do the geometry and the flag distribution enter in different ways?

**Target.** Maximize $`\Pr(S\subseteq R)`$ over feasible cover sets. Use the best-cover bound and the CNOT realization to prove equality.

**Dependencies.** M09, M15, M16.

**Connection.** Correlation among flags changes which cover to choose. The geometric criterion stays fixed for the given schedule. For imperfect reports use the new information weight instead of survival probability, preserving the same exact all-unitary cover criterion.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md) · [Imperfect records](../science/05-imperfect-erasure-records.md#exact-information-for-arbitrary-preprocessing).

### M18 Contiguous light cones on a line

**Question.** How many input cells can one output reach in a depth budget?

**Target.** Derive the bound $`2d`$ for $`d\ge1`$ from the first reverse layer and subsequent endpoint growth. Account for the singleton cone at zero depth.

**Dependencies.** M06, M07, M14.

**Connection.** Substituting the line geometry converts coverage into a sharp lower bound on the number of output cells that must survive.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md).

### M19 Block circuits that meet the line bound

**Question.** How can a line circuit match the cone-size bound?

**Target.** Partition the line into blocks of at most $`2d`$ cells. Accumulate from both ends and use a final gate to combine the results in each block.

**Dependencies.** M16, M18.

**Connection.** Each block contributes one output and uses one gate per removed support site. The construction sets both depth and gate count.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md).

### M20 Depth as a loss resource

**Question.** How does more time for coherent gates affect the shot cost?

**Target.** Read the independent-survival optimum $`\eta^{\lceil n/(2d)\rceil}`$ for $`d\ge1`$, with $`\eta^n`$ at depth zero. Compare this to the exact schedule-dependent value when the schedule is fixed.

**Dependencies.** M09, M17–M19.

**Connection.** The depth budget changes how many independent survival events a usable shot must satisfy.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md).

### M21 A parity path through noisy layers

**Question.** What object replaces a single feasible cover when noise acts between gates?

**Target.** Describe a sequence of Pauli labels and the stepwise condition that an acted pair begins and ends in either its identity or traceless sector.

**Dependencies.** M04–M06, M11, M16.

**Connection.** Paths carry both output coverage and the order in which the signal meets noisy channels.

**Read.** [Noisy circuits](../science/02-noisy-circuits.md).

### M22 Controlling coherent mixing

**Question.** Why can a superposition of Pauli paths be bounded by a single path?

**Target.** Propagate the terminal diagonal weight backward by multiplying by squared noise gains and taking the greatest downstream weight within each gate sector.

**Dependencies.** M11, M13, M15, M21.

**Connection.** A general unitary can mix phase and direction within a sector. The diagonal majorant bounds the full quadratic form, including interference between paths. The same recursion works for quantum records because the new terminal form remains diagonal in data Pauli coordinates.

**Read.** [Noisy circuits](../science/02-noisy-circuits.md) · [Watrous §§1.1, 4.1](WATROUS_BRIDGE.md#reading-route) · [Imperfect records](../science/05-imperfect-erasure-records.md).

### M23 Building an optimal noisy circuit

**Question.** When can all the backwards maxima be attained together?

**Target.** Choose a maximizing path and realize its transitions with local Clifford gates. Multiply the known gains and the final support-survival weight.

**Dependencies.** M16, M21, M22.

**Connection.** The single Pauli path both attains the information bound and provides a measurement rule for arbitrary states. For signed probes, pull back the three endpoint Pauli operators and recover the matched Clifford information. Compare it with the binary probabilities of the non-Clifford sweep.

**Read.** [Noisy circuits](../science/02-noisy-circuits.md) · [weak sign parity](../science/04-weak-parity-endpoint.md).

### M24 The depolarization threshold

**Question.** When should an optional compression gate be used?

**Target.** In the line model, track the one-gate cost of reducing the output support by one. Compare per-active-gate squared gain $`\lambda^2`$ to per-cell survival $`\eta`$.

**Dependencies.** M19, M20, M23.

**Connection.** The threshold separates the favorable regimes for full depth compression and direct readout, with ties at equality. Compare independent and collective flag weights. Use the finite product-record spectral sum and its square-root prefactor to identify a regime in which separate flag readout favors compression but collective flag readout favors avoiding noisy gates in exponential order.

**Read.** [Noisy circuits](../science/02-noisy-circuits.md) · [Collective record readout](../science/06-collective-record-readout.md#consequence-for-gate-scheduling).

### M25 An unbiased score on all shots

**Question.** How can the retained records recover an arbitrary input's parity mean?

**Target.** Multiply the observed local signs when the predetermined support survives. Score other flags as zero, and normalize by the known survival probability and signed gain. For imperfect quantum records, multiply the data sign by the eigenvalue of the calibrated record observable and verify its all-state first and second moments.

**Dependencies.** M02, M09, M17, M23.

**Connection.** Only successful flags have a score magnitude, but all preparations contribute to its normalization and variance bound.

**Read.** [Estimation](../science/03-estimation.md) · [Watrous §2.3](WATROUS_BRIDGE.md#reading-route) · [Imperfect records](../science/05-imperfect-erasure-records.md#an-attaining-all-state-measurement).

### M26 Precision and confidence

**Question.** Why does the inverse information determine the number of shots?

**Target.** Relate the score's second moment to inverse survival times inverse squared gain. Use independent block means and a median for confidence amplification.

**Dependencies.** M12, M25.

**Connection.** An estimator with bounded second moment achieves the predicted scaling for every input state, including states outside the hard family.

**Read.** [Estimation](../science/03-estimation.md).

### M27 A pair of hard inputs

**Question.** How does a local sensitivity identity constrain finite-sample estimation?

**Target.** Choose opposite small parity means. Use the commuting survivor blocks to bound their distinguishability by the same weighted squared signal as at the center. When quantum records are not commuting, bound the root fidelity for the hard pair using the classical Fisher information of every POVM and extend it under adaptive classical settings.

**Dependencies.** M10, M13, M15, M22.

**Connection.** An accurate estimate would distinguish the pair. Products of independently prepared outputs, or a chain rule for adaptive classical records, then force the same copy scaling.

**Read.** [Estimation](../science/03-estimation.md) · [Watrous §§3.1, 3.2](WATROUS_BRIDGE.md#reading-route) · [Imperfect records](../science/05-imperfect-erasure-records.md#finite-confidence-copy-law).

### M28 The cost of lost information

**Question.** How does losing part of the record differ from losing the parity signal altogether?

**Target.** Show that the hard-family outputs coincide when every eligible path has zero surviving squared gain. Explain why more copies cannot recover parity in this regime. For noncommuting records with positive information, use the bound at a single memory cut and then at repeated cuts to identify the cost of storing too few coherent levels.

**Dependencies.** M17, M23, M25, M27.

**Connection.** Zero value is an identifiability obstruction. A very small positive value still allows an estimate. For qubit records, the limiting exponential rate can be optimal even while the fraction of information retained vanishes.

**Read.** [Estimation](../science/03-estimation.md) · [Watrous §3.1](WATROUS_BRIDGE.md#reading-route) · [Repeated compression](../science/07-streaming-record-memory.md#repeated-compression).

### M29 Checking the model boundary

**Question.** Which physical changes affect the theorem's resources?

**Target.** Follow the two-cell example in which reset produces two readable copies of a compressed parity sign. Relate that extra resource to the absence of clean ancillas and intermediate records in the theorem.

**Dependencies.** M12, M17, M23, M25.

**Connection.** The example gives a concrete test for whether a hardware proposal uses the terminal-erasure model or a more powerful interface. For the five-cell weak-sign experiment, trace which gates can influence the surviving endpoint in four pair layers. Connect the vacuum and single-excitation probabilities to the endpoint Fisher bound. For pure survival records, explain the nested symmetric-subspace projection. For mixed records, track the spin path classically and a band of counts coherently. Explain why the score second moment needs a separate bound even when all rejections score zero.

**Read.** [Terminal erasure](../science/01-terminal-erasure.md) · [weak sign parity](../science/04-weak-parity-endpoint.md) · [Collective record readout](../science/06-collective-record-readout.md#streaming-receiver-for-pure-qubit-survival-records) · [Keeping part of a record coherent](WATROUS_BRIDGE.md#keeping-part-of-a-record-coherent).

### M30 One measurement design rule

**Question.** How do circuit geometry, gate noise and terminal loss jointly determine statistical cost?

**Target.** Identify the permitted support transitions and calibrated weights, find an optimal path or cover, implement its circuit, and apply the matching statistical guarantee. For independent noncommuting qubit records, compare the memory needed to keep a fixed fraction of the information with the requirement for exact saturation.

**Dependencies.** M17–M29.

**Connection.** Connect the optimal information, the constructive measurement, and its lower bound on copies within a single accounting of physical resources. For weak sign parity, form a table of information per attempted block for the fixed non-Clifford sweep, matched Clifford circuit, and full-system measurement. Identify which readout restriction changes the weak-angle order on five cells. Synthesize the perfect, uninformative, separately measured, and collective flag cases; explain why noncommuting flag states can improve the whole parity information exponentially without adding preprocessing gates.

**Read.** [Estimation](../science/03-estimation.md) · [weak sign parity](../science/04-weak-parity-endpoint.md) · [Collective record readout](../science/06-collective-record-readout.md) · [Streaming theorem](../science/07-streaming-record-memory.md#task-and-result) · [Exact memory](../science/07-streaming-record-memory.md#exact-readout-requires-more-memory).

## Exact streaming memory is set by the spectrum

Count the spectral products for two copies of the lists (1, 2, 4) and (1, 2, 5). Which repeated products survive a generic perturbation, and which require exact resonance?

[Starting result](../science/07-streaming-record-memory.md) · [Solution](../science/record-spectrum.md) · [Finite example](../verification/check_record_spectrum.py)
