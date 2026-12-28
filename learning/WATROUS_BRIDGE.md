# From Watrous to parity readout under erasure

A row of qubits encodes a binary sign, the product of their individual $`Z`$ measurement outcomes. Losing even one qubit can make that sign inaccessible. A coherent circuit can move its dependence onto fewer outputs before loss. The problem is to choose where to put the sign and how many noisy gates it is worth using.

## Reading route

The educational anchor is John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. The links below point to the author's standard-layout chapter manuscripts. [Author's book page](https://cs.uwaterloo.ca/~watrous/TQI/)

| Foundation | Reading | Use in this project |
|---|---|---|
| Tensor products, partial trace, and operator inner products | [Chapter 1, §1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Tensor Pauli coordinates, norm preservation under conjugation, and reductions to surviving cells |
| States, channels, and measurements | [Chapter 2, §§2.1–2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | The unknown state, a known circuit followed by a flagged channel, and readout probabilities |
| Discrimination and fidelity | [Chapter 3, §§3.1–3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | Two nearby parity means as a test, and the amount of evidence a record can retain |
| Mixed-unitary channels | [Chapter 4, §4.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf) | Pauli mixtures and depolarization with known attenuation |
| Permutations and symmetric subspaces | [Chapter 7, §7.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) | Prefix projections and the support of the pure-record observable |

The [milestone map](MILESTONES.md) follows the project argument. The science pages derive the geometric limit, the noisy-circuit optimum, the statistical guarantee, the weak-sign endpoint bound, and the cost of keeping a quantum record coherent.

## Registers, coordinates, and flags

Watrous assigns a complex Euclidean space to each finite register. Here the input register has $`n`$ cells with a two-dimensional factor each. A new trial receives an independent preparation of the same density operator $`\rho`$. Correlations within a preparation are allowed.

For operators on $`n`$ qubits, use the book's Hilbert–Schmidt inner product divided by the dimension $`2^n`$. The tensor products of $`I,X,Y,Z`$ then have unit norm. The support $`\mathrm{supp}(Q)`$ of a Pauli string $`Q`$ consists of its nonidentity factors. An erased cell is traced out. Every nonidentity single-cell Pauli is traceless, so the contribution of $`Q`$ vanishes unless each site in its support survives.

Treat the survivor set $`R`$ as a classical register. Its value selects a block in a direct-sum output. The normalized state of that block comes from tracing out the lost cells after the circuit. Its weight is the probability of the flag, which is common to all input states. The key quantity is $`w(S)=\Pr(S\subseteq R)`$, the probability of retaining every output used in support $`S`$.

## Two cells and one gate

Let $`m=\mathrm{Tr}(\rho\,Z_{1}Z_{2})`$ be the input parity mean. With independent survival probability $`\eta`$ per cell and direct measurement, the product of both signs has mean $`m`$ on the event that both cells survive. This event has probability $`\eta^2`$.

Apply a CNOT with cell 1 controlling cell 2. If its unitary is $`U`$, then

```math
U^\dagger (I\otimes Z) U = Z\otimes Z.
```

Measuring $`Z`$ on the target after the gate gives the desired mean for any input. Only the target must survive, with probability $`\eta`$. Score $`Y/\eta`$ when it survives, where $`Y\in\{-1,1\}`$ is the measured sign, and zero otherwise. The score has mean $`m`$ and second moment $`1/\eta`$. Every preparation counts toward the shot budget.

Suppose the optional CNOT is followed by two-qubit depolarization with attenuation $`\lambda`$ on every nonidentity two-qubit Pauli. The target sign then has mean $`\lambda m`$ conditional on survival. For $`\lambda\ne 0`$, score $`Y/(\eta\lambda)`$ when it survives. The second moment is now $`1/(\eta\lambda^2)`$. Direct readout has second moment $`1/\eta^2`$, giving the threshold $`\lambda^2=\eta`$ between the two choices under this noise model. [Noisy circuits and the line law](../science/02-noisy-circuits.md)

## From the example to the proof

**Calculate the information retained.** Consider the family $`\rho_\theta=2^{-n}(I+\theta P)`$ with $`P=Z^{\otimes n}`$. Its parity mean is $`\theta`$. At $`\theta=0`$, every conditional survivor state is maximally mixed. If the evolved parity has Pauli coefficients $`c_Q`$, project those coefficients to strings on the surviving cells. The quantum Fisher information at the center is the flag average of the surviving squared norms.

```math
F_Q(0)=\sum_Q c_Q^2 w\bigl(\mathrm{supp}(Q)\bigr).
```

The science proof uses the symmetric logarithmic derivative at the center. Its simple form here follows because multiplication by a maximally mixed state is scalar. [Terminal erasure](../science/01-terminal-erasure.md)

**Find the best circuit.** A Pauli contribution can have a nonzero coefficient only when the backward cones from its support cover the original row. The norm bound gives the largest feasible survival weight as an upper bound. Propagating an output string backward through CNOTs realizes the whole input parity from any feasible cover. With interleaved Pauli-diagonal noise, the proof tracks a sequence of Pauli labels through the circuit. Each gate preserves the identity and traceless sectors on its pair. Backward maximization within those sectors bounds general unitary mixing, and matching Clifford transitions attain the resulting path weight. [Terminal erasure](../science/01-terminal-erasure.md) · [Noisy circuits](../science/02-noisy-circuits.md)

**Translate information into preparations.** For two choices of $`\theta`$ with opposite small means, the conditional output states commute within each flag because they are linear functions of the same perturbation operator. Their distinguishability scales with the same weighted squared signal. Using this pair for a testing lower bound and calibrating a parity-sign score for arbitrary inputs yields matching sample orders. [Estimation](../science/03-estimation.md)

## Fresh probes and a weak parity signal

Prepare each cell in $`|+\rangle`$ and rotate it around $`Z`$ by $`s_j\theta`$, with the sign product having mean $`\lambda`$ under the parity-tilted uniform sign law. At $`\lambda=0`$, each cell has state $`(I+\cos\theta\,X)/2`$. The derivative with respect to $`\lambda`$ is the full string $`(\tfrac12\sin\theta)^kY^{\otimes k}`$ in the physical Pauli basis. Work in the single-cell $`X`$ basis to see that this derivative couples bit strings to their complements.

Use the measurement formalism in Watrous §2.3 to write the Fisher information of a binary endpoint record as $`(\partial_\lambda p)^2/[p(1-p)]`$. A rare outcome can improve the weak-angle order because its probability appears in the denominator. The non-Clifford sweeps use this mechanism. For the unrestricted measurement, resolve complementary pairs and read their two phase-aligned superpositions. The symmetric logarithmic derivative uses a different baseline probability for each pair.

Pull the rare-outcome projector back through the circuit, using the same adjoint-channel idea as in the CNOT example. Its overlap with the vacuum and single-excitation inputs controls how rare that outcome can be. The five-cell depth bound combines that condition with the available pair gates. The [weak-parity proof](../science/04-weak-parity-endpoint.md) gives both the depth converse and the matching exponent. [Temporal-Parity-Memory](https://github.com/GoGoKo699/Temporal-Parity-Memory)

## From perfect flags to imperfect quantum records

In Watrous's channel language, an unmarked terminal replacement is a partial trace followed by preparation of a maximally mixed state on that slot. The receiver carries all output slots, together with a calibrated survivor-dependent record. Let $`A_S`$ be the subnormalized record state for joint survival of a candidate support, and $`\tau`$ the record marginal. The symmetric multiplication equation

```math
(\tau L_S+L_S\tau)/2=A_S
```

defines the record observable $`L_S`$. For a classical report it is just the posterior joint-survival probability; its square mean determines the information. For a quantum report it is an operator, and measuring its eigenvalue gives the calibrated weight. The equality $`\mathrm{Tr}(\tau L_S^2)=\mathrm{Tr}(A_{S}L_{S})`$ is the second-moment identity needed for the all-state estimator. [Imperfect records](../science/05-imperfect-erasure-records.md)

Watrous's Chapter 3 also gives fidelity as a distinguishability measure. In the imperfect-record model, nearby opposite parity means produce noncommuting output states, so use root fidelity rather than treating the data and record as a fixed common eigenbasis. Fidelity's monotonicity and tensor-product rule allow the same copy lower bound even when classical choices of fresh-copy circuit use earlier readout results.

For two independent cells with survival probability one half and records $`|0\rangle`$ on survival and $`|+\rangle`$ on loss, separately measuring the flags yields joint-survival information $`(3/8)^2=9/64`$. Measuring the two-record observable instead gives $`7/48`$. For larger supports the difference grows exponentially up to a square-root factor. The pure-record observable is supported only on the symmetric sector, so a streaming receiver can keep a coherent Dicke label rather than all record qubits. The finite spectral estimate and receiver are project-specific derivations; the book supplies the foundational channel, measurement and state-discrimination concepts. [Collective record readout](../science/06-collective-record-readout.md)

## Keeping part of a record coherent

Watrous §§2.2–2.3 let us describe a detector that keeps a classical outcome and a quantum state. Each outcome selects a completely positive map. Its output trace includes the probability of reaching that branch. Apply the same map to the average record and to the all-survive substate. The two outputs now describe exactly the information available to the next step. This is why the [memory converse](../science/07-streaming-record-memory.md#why-small-memories-lose-information) bounds a pair of operators in each branch.

Watrous Proposition 7.1 writes the projector onto the symmetric subspace as the average of permutations. Every permutation-invariant observable commutes with this projector, even if the observable has nonzero components outside that subspace. This distinction matters when the survival record is mixed.

Think of a measurement on a prefix of four records. Its computational basis has 16 strings, but their counts of ones run only from zero to four. Once the total spin and its path are known, there is at most one vector for each count. For the [mixed example](../science/07-streaming-record-memory.md#which-moments-matter) the signal-weighted mean count is about 1.224. The half-width-one test accepts counts one and two together. Asking which count occurred would erase their coherence. A count test at every prefix keeps the live register small even on a long stream.

There are two different costs to track. Rejected shots score zero, so the score correlates less strongly with actual survival. On accepted shots the final observable can still connect the allowed band to its complement, so the score variance needs its own calculation. In Watrous's measurement notation the effect on a retained subspace with projector $`P`$ is $`P M_y P`$ for outcome $`y`$. If the original observable was $`L`$, the second moment uses $`P L^2 P`$. Squaring the compressed observable would miss the positive term $`P L(I-P)L P`$.

The [streaming receiver](../science/07-streaming-record-memory.md) combines this measurement rule with angular momentum addition and probability estimates for two correlated counts. Those additional ingredients explain why a square-root number of levels keeps a fixed fraction of the information, while exact readout needs linearly many. [Research sources](../references/RELATED_WORK.md#coherent-storage-between-records)
