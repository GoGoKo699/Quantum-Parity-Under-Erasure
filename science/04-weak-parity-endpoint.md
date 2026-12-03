# Weak sign parity at a surviving endpoint

Five fresh probes on an open line carry parity Fisher information of order $`\theta^6`$ under unrestricted readout. If only an endpoint survives after four nearest-neighbor pair layers, the optimal order is $`\theta^8`$. A four-layer circuit attains $`\sin^8\theta/4`$. At the same depth the optimal Clifford value is $`\sin^{10}\theta`$.

This result uses the fresh-probe sign source and complementary histories of [Temporal-Parity-Memory](https://github.com/GoGoKo699/Temporal-Parity-Memory/blob/main/science/endpoint-erasure.md). The [terminal-erasure theorem](01-terminal-erasure.md) supplies the schedule and loss model. The weak sign source has a rotation-dependent product baseline, so the maximally mixed baseline of that theorem gives a different Fisher-information problem.

## Sign source and resource

Prepare $`|+\rangle^{\otimes k}`$ and apply $`\exp(-is_j\theta Z/2)`$ to probe $`j`$. The signs have law $`2^{-k}(1+\lambda\prod_j s_j)`$ with $`|\lambda|\le1`$. The parameter estimated is the parity bias $`\lambda`$. The known angle satisfies $`0<\theta<\pi/2`$, and all Fisher information below is evaluated at $`\lambda=0`$. Each attempt uses $`k`$ probes and signed rotations.

Use the history basis $`|0\rangle=|+\rangle`$, $`|1\rangle=|-\rangle`$. Write $`b=\sin^2(\theta/2)`$, $`a=1-b`$, and $`t=\tfrac12\sin\theta`$. With $`u=ab=t^2`$, the averaged input family is

```math
\rho_\lambda=\operatorname{diag}(a,b)^{\otimes k}+\lambda(-t)^kY^{\otimes k},
```

where $`X,Y,Z`$ below are the usual matrices in the history basis. Indeed the single-site state in that basis is $`\operatorname{diag}(a,b)-s_jtY`$. Averaging over signs removes every partial parity term.

Apply disjoint nearest-neighbor pair gates in each layer, with local gates available. After preprocessing, trace out all cells except site 1. This erasure is independent of the signs. There is no extra quantum system, reset, intermediate measurement, or retained syndrome record. The observer may measure the endpoint by any POVM. The benchmark records all outcomes per attempt.

| Number of probes | Endpoint construction at depth $`k-1`$ | Optimal Clifford endpoint | Unrestricted joint readout, leading term |
| --- | --- | --- | --- |
| $`3`$ | $`\sin^4\theta/4`$ | $`\sin^6\theta`$ | $`(3/4)\theta^4`$ |
| $`5`$ | $`\sin^8\theta/4`$, optimal order | $`\sin^{10}\theta`$ | $`(5/8)\theta^6`$ |

## Angle-independent circuits

On neighboring cells labeled left and right, let $`K=\mathrm{CNOT}_{L\to R}(I\otimes R_z(\pi/2))`$. The unitary sends $`Y\otimes Y`$ to $`-Y\otimes I`$ under conjugation. On diagonal product inputs it leaves the left marginal unchanged.

For three cells put $`K`$ on edge $`(2,3)`$. For five cells use three successive $`K`$ gates on $`(4,5),(3,4),(2,3)`$. In either case, the final $`(1,2)`$ gate maps the ordered states $`|00\rangle,|\psi_-\rangle,|\psi_+\rangle,|11\rangle`$ to $`|00\rangle,|01\rangle,|10\rangle,|11\rangle`$, where $`|\psi_\pm\rangle=(|01\rangle\pm|10\rangle)/\sqrt2`$. Read site 1 in the history basis. Its outcome 1 corresponds just before the final gate to the projector

```math
P_{12}=|11\rangle\langle11|+|\psi_+\rangle\langle\psi_+|.
```

Before that gate the baseline on sites 1 and 2 is $`\operatorname{diag}(a,b)^{\otimes2}`$. Each of the $`k-2`$ Clifford gates gives one minus sign and introduces an identity whose trace contributes a factor of 2. The resulting parity derivative is $`(\sin^k\theta/4)Y\otimes Y`$. Thus outcome 1 has probability $`b^2+ab=b`$ at zero and derivative $`\sin^k\theta/4`$, since $`\operatorname{Tr}(P_{12}Y\otimes Y)=1`$. The Fisher information of the two-outcome distribution is

```math
\frac{(\sin^k\theta/4)^2}{b(1-b)}=\frac{\sin^{2k-2}\theta}{4}.
```

## Five cells and four layers

The endpoint must have site 5 in its backward light cone to have nonzero parity derivative. At depth four this forces the forward sequence $`(4,5),(3,4),(2,3),(1,2)`$. The first layer can also use $`(2,3)`$ or $`(1,2)`$, and the second can also use $`(1,2)`$. An optional first-layer $`(1,2)`$ gate commutes with the first two gates on the right and can be absorbed into the second-layer $`(1,2)`$ gate. All remaining gates outside the backward cone drop out. Local gates can be absorbed into the pair gates and the terminal readout.

Write the part acting before every remaining left-only gate as $`V=D_{34}(A_{23}\otimes B_{45})`$, with $`A=I`$ if the first layer has no $`(2,3)`$ gate. The optional second-layer $`(1,2)`$ gate commutes with $`D_{34}`$. The final gates on sites 1 through 3 can therefore be absorbed into the pullback of an endpoint projective measurement. Its effect on these sites is a rank-four projector $`P`$.

### A uniform rank bound from low-weight histories

For a history $`x\in\{0,1\}^5`$, let $`\sigma_x=\operatorname{Tr}_{45}(V|x\rangle\langle x|V^\dagger)`$. Sum the vacuum and all five single-excitation histories to form

```math
R=\sum_{|x|\le1}\sigma_x
 = |0\rangle\langle0|_1\otimes M+|1\rangle\langle1|_1\otimes N.
```

Here $`M`$ contains five terms, and $`N`$ is a density matrix on sites 2 and 3. We show that $`M`$ always has rank at least three.

Let $`a_0,a_1,a_2`$ be the images of $`00,10,01`$ under $`A`$ and $`b_0,b_1,b_2`$ the corresponding images under $`B`$. First hold the right pair in $`b_0`$. The gate $`D`$ and trace over sites 4 and 5 give a channel $`\Lambda`$ on site 3. If its Kraus span contains an invertible matrix $`L`$, the support of $`M`$ contains all three independent vectors $`(I_2\otimes L)a_j`$. This follows because the support of a sum of positive matrices contains the ranges of each term, including all the individual Kraus images and their linear combinations.

If there is no such matrix, the Kraus span consists entirely of singular $`2\times2`$ matrices. Any such nonzero linear space has a common kernel or a common range. To see this, fix a nonzero rank-one matrix in the span. A second rank-one matrix must share its range or kernel since otherwise their sum is invertible. Two matrices sharing only opposite choices cannot coexist, since their sum would also be invertible. Trace preservation excludes the common kernel. Thus $`\Lambda`$ replaces site 3 by a pure state $`|r\rangle`$. The first three histories then span all of $`\mathcal H_2\otimes|r\rangle`$. In fact the partial trace of $`\sum_{j=0}^2|a_j\rangle\langle a_j|=I_{23}-|a_3\rangle\langle a_3|`$ is at least $`I_2`$, where $`a_3=A|11\rangle`$.

The site-4 marginal of $`b_0`$ must now be pure, say $`|\beta\rangle`$. A full-rank marginal, paired with a maximally mixed input on site 3, would retain full rank under $`D`$ and give a full-rank site-3 output. Unitarity of $`D`$ maps $`\mathcal H_3\otimes|\beta\rangle`$ onto $`|r\rangle\otimes\mathcal H_4`$, and maps the corresponding orthogonal subspace onto $`|r^\perp\rangle\otimes\mathcal H_4`$. At least one of $`b_1,b_2`$ has a nonzero site-4 component along $`|\beta^\perp\rangle`$, since three orthogonal vectors cannot fit in $`|\beta\rangle\otimes\mathcal H_5`$. Combine this right-pair input with $`a_0`$. Its contribution to $`M`$ has positive weight on $`\mathcal H_2\otimes|r^\perp\rangle`$ and supplies the third support direction.

### Turning rank into a Fisher-information bound

The third largest eigenvalue of $`M`$ is strictly positive for every choice of $`A,B,D`$. By continuity and compactness of the three two-qubit unitary groups, it has a strictly positive uniform lower bound. The top eigenvalue of $`N`$ is at least $`1/4`$. Therefore there is a rank-four projector $`\Pi`$, block diagonal in site 1, with $`R\succeq c\Pi`$ for a universal $`c>0`$. Take three eigenvectors from $`M`$ and one from $`N`$.

The reduced tangent apart from its prefactor is $`T=\operatorname{Tr}_{45}(VY^{\otimes5}V^\dagger)`$. It is off-diagonal on site 1, since $`V`$ leaves that site alone. Consequently $`\operatorname{Tr}[(I-\Pi)T]=0`$. With $`L_P=\operatorname{Tr}(PR)`$, the equal ranks of $`P`$ and $`I-\Pi`$ give

```math
\|P-(I-\Pi)\|_2^2=2\operatorname{Tr}(P\Pi)\le \frac{2L_P}{c},\qquad
|\operatorname{Tr}(PT)|^2\le \frac{2\|T\|_2^2}{c}L_P.
```

Here the norm is Hilbert–Schmidt, and $`\|T\|_2`$ is uniformly bounded. The event probability $`p`$ at zero is at least $`a^4bL_P`$ because each vacuum or single-excitation history has probability at least $`a^4b`$. Relabel the event so $`p\le1/2`$. Its derivative is $`(-t)^5\operatorname{Tr}(PT)`$ and its information is at most a constant times $`t^{10}/(a^4 b)=O(\theta^8)`$. If $`L_P=0`$, the tangent vanishes. The symmetric logarithmic derivative of the full-rank endpoint state has a two-outcome projective measurement, so this proves the upper bound for every endpoint POVM. The constant is uniform over the gates and readout. In particular the bound still holds if these depend on the known $`\theta`$.

## Matched comparisons

**Clifford endpoint.** Pull back each endpoint Pauli. It remains a single Pauli string. Only the string $`\pm Y^{\otimes k}`$ has a nonzero trace against the input tangent. At most one endpoint axis pulls back to this string, and the baseline expectation on that axis is zero. The qubit information is then $`\sin^{2k}\theta`$, or zero if no axis has the full string. The Clifford sweep applying $`K`$ on every edge from right to left attains equality. A shorter endpoint cone gives zero for all gates.

**Unrestricted readout.** The tangent pairs each history with its complement, as in the parity measurement of [Bennett, Mor and Smolin](https://doi.org/10.1103/PhysRevA.54.2675), which was analyzed there for mutual information. For a pair with weights $`w,k-w`$, read its two equal-amplitude superpositions with the phase of the $`Y^{\otimes k}`$ matrix element. Their individual probabilities at zero are $`(a^{k-w}b^w+a^wb^{k-w})/2`$ and their derivatives have magnitude $`t^k`$. This measurement diagonalizes the symmetric logarithmic derivative inside each pair, so it is optimal. In particular,

```math
J_k=4t^{2k}\sum_{w=0}^{(k-1)/2}
 \frac{\binom{k}{w}}{a^{k-w}b^w+a^wb^{k-w}},\qquad
J_3=12u^2+\frac{4u^3}{1-3u},\qquad
J_5=40u^3+\frac{20u^4}{1-3u}+\frac{4u^5}{1-5u+5u^2}.
```

**Attempted blocks.** Both outcomes from every endpoint attempt enter the information calculation. For separate independent blocks at a fixed nonzero bias magnitude and fixed error probability, the five-cell numbers of attempts scale as $`\Theta(\theta^{-8})`$ with general depth-four gates, $`\Theta(\theta^{-10})`$ with matched Clifford gates, and $`\Theta(\theta^{-6})`$ with unrestricted readout. To see the connection to a fixed bias, write each outcome distribution as $`p_i\pm\mu d_i`$. Its squared Hellinger difference without a factor of one half is between $`\mu^2\sum_i d_i^2/p_i`$ and $`2\mu^2\sum_i d_i^2/p_i`$, by rationalizing each square-root difference. The classical affinity multiplies over independent repetitions. Each block costs five physical slots. The theorem specifies the optimal exponent at this depth, and the displayed circuit supplies an explicit attainable coefficient.

Run the [verification](../verification/README.md) to reproduce the finite circuit identities and the full-system benchmark.
