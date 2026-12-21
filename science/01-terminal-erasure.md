# Terminal erasure and parity

Loss of even one qubit can hide a string parity. If the readout reports which cells survived, a circuit applied before measurement can collect parity into a smaller set of cells. The geometry of that circuit and the law of the loss flags determine exactly how much information survives.

## Model

Each of $`n\ge 1`$ cells holds one qubit. A dual-rail realization has one excitation per cell, with the logical basis specified by the occupied rail. The target is the mean of $`P=Z^{\otimes n}`$ in an arbitrary input state $`\rho`$. The experiment consumes independent preparations of the same state. In one shot the experimenter may apply a unitary $`U`$ in a fixed schedule of layers of disjoint pairs, with local gates available. All preprocessing acts on the input cells. The model supplies no extra initialized systems, reset, or intermediate outcome record. Terminal loss traces out the erased cells, returns the survivor set $`R`$, and leaves the surviving cells available for an arbitrary measurement. The distribution of $`R`$ is input- and gate-independent. Erasures within a shot may be correlated.

Let $`B_i`$ be the set of input cells in output cell $`i`$’s backward light cone through the scheduled pairs. Reverse one layer by adding the partner of every reached cell. The cone of a set $`S`$ is $`B(S)=\bigcup_{i\in S} B_i`$. Define its survival probability $`w(S)=\Pr(S\subseteq R)`$.

## The light-cone cover theorem

Consider the valid one-parameter family $`\rho_\theta=2^{-n}(I+\theta P)`$ for $`|\theta|\le 1`$. Its parity mean is $`\theta`$. The maximum per-preparation quantum Fisher information at $`\theta=0`$, over all preprocessing unitaries on the schedule, is

```math
p_*=\max_{S:\, B(S)=[n]}\Pr(S\subseteq R).
```

A circuit of CNOTs attains the maximum. It compresses the parity to one $`Z`$ string on an optimal set $`S`$. Whenever $`S\subseteq R`$, local $`Z`$ readout and multiplication of the outcomes give a parity sample with mean $`\mathrm{Tr}(\rho P)`$ for every input. The success probability is $`p_*`$, independent of the state. The [estimation theorem](03-estimation.md) turns this into a sharp sample bound with every preparation charged.

### The upper bound

Use the Hermitian Pauli-string basis with $`2^{-n}\mathrm{Tr}(PQ)=\delta_{P,Q}`$ for basis elements. Expand $`UPU^\dagger=\sum_Q c_Q Q`$. Unitary conjugation gives $`\sum_Q c_Q^2=1`$. Conditional on $`R`$, the output state on the surviving cells is

```math
2^{-|R|}\bigl(I_R+\theta T_R\bigr),\qquad
T_R=\sum_{Q:\, \mathrm{supp}(Q)\subseteq R}c_Q Q|_R .
```

At zero, the conditional state is maximally mixed and the symmetric logarithmic derivative is $`T_R`$. Thus its Fisher information is $`2^{-|R|}\mathrm{Tr}(T_R^2)`$. The flagged output is a direct sum with fixed flag weights, so the information summed over flags is

```math
J(U)=\sum_Q c_Q^2\,w(\mathrm{supp}(Q)).
```

For a coefficient to be nonzero, $`U^\dagger Q U`$ must have nonzero inner product with $`P`$. The pulled-back operator is identity on every cell outside $`B(\mathrm{supp}(Q))`$. If any input cell is missing from that cone, the trace of $`Z`$ on that cell makes the inner product zero. Every weight in the sum is therefore at most $`p_*`$, which gives the converse. This bound already grants an optimal joint measurement on the survivors.

### The attaining circuit

Take the output observable $`Z_S`$, the product of one $`Z`$ on each chosen cell. Traverse the prescribed matching layers backward. On an edge with exactly one supported cell, use that cell as the CNOT target so pullback spreads its $`Z`$ to the partner. On other scheduled edges use identity. At the end the support is precisely $`B(S)`$ and every factor is $`Z`$. A cover therefore gives $`U^\dagger Z_S U=P`$. Running the circuit forward and multiplying the surviving signs implements the stated measurement. If the physical gates must keep one excitation in each dual-rail cell, each logical CNOT is a basis permutation within that sector and extends by identity on its orthogonal complement.

For independent but heterogeneous survival probabilities $`\eta_i`$, the optimization is a weighted set cover with weights $`-\log\eta_i`$ for positive $`\eta_i`$. Under correlated loss, the objective uses the joint survival probabilities. Two patterns with the same per-cell survival rates can give different scores for the same cover.

For example, take four cells and the one-layer schedule with pairs $`(1,2)`$ and $`(3,4)`$. A cover chooses at least one output from each pair. Independent survival with probability one half gives $`p_*=1/4`$. If the survivor set is equally likely to be $`\{1,3\}`$ or $`\{2,4\}`$, the best cover reaches $`p_*=1/2`$. If it is equally likely to be $`\{1,2\}`$ or $`\{3,4\}`$, then $`p_*=0`$. All three laws give the same survival probability for every cell.

## Optimizing on a line

Let every cell survive independently with probability $`\eta`$ and allow any open-line matching schedule of depth at most $`d`$. At depth zero the smallest cover has size $`n`$. For $`d\ge1`$, each individual cone has size at most $`2d`$. The first reverse layer reaches at most two adjacent cells, and each subsequent layer can extend each end of the interval by at most one. Thus any cover has size at least $`\lceil n/(2d)\rceil`$.

To attain that size, tile the line into consecutive blocks of length at most $`2d`$. Split each block into adjacent halves of length at most $`d`$. In each half, accumulate its parity by an inward CNOT sweep to the site at the join. Run the sweeps in parallel and combine the two halves across the join on the final layer. A singleton needs no gate. This uses $`n-\lceil n/(2d)\rceil`$ CNOTs, consumes no additional qubits, and puts the parity on one output cell per block. Equivalently, the selected output of each block has a backward cone that covers the block. The exact optimum is

```math
p_* =
\begin{cases}
\eta^n & d=0,\\
\eta^{\lceil n/(2d)\rceil} & d\ge1 .
\end{cases}
```

At fixed $`0\lt \eta\lt 1`$, a fixed depth leaves an exponential sample cost in the string length. For growing $`n`$ and fixed accuracy and confidence, polynomial sample cost holds if and only if the depth is $`\Omega(n/\log n)`$. Depth $`\lceil n/2\rceil`$ suffices to concentrate the whole parity on one cell. With in-circuit noise, further compression can reduce information. The [noisy circuit theorem](02-noisy-circuits.md) gives the exact tradeoff for Pauli-diagonal noise.

## Why the control assumptions matter

A reliable, retained pre-loss measurement of every $`Z`$ would already give the full parity. Reset also changes the bound, even with no retained intermediate record. For two cells, first compute parity into one cell with a CNOT, reset the other to zero, and copy the stored bit into it with a second CNOT. With independent loss, either survivor can supply the parity, and the reveal probability is $`1-(1-\eta)^2`$. With unitary-only preprocessing, the optimum is $`\eta`$ for the same two-cell case. These are different physical access models. For loss occurring inside gates or depending on the encoded state, the terminal partial-trace expression requires a different channel model.

If replacements have no visible marker and only a noisy location record is supplied, the survival probability is no longer the correct information weight. The [imperfect-record theorem](05-imperfect-erasure-records.md) gives the replacement weight, reducing to the result on this page for perfect flags.
