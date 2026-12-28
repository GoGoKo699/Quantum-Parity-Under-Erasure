# Collective readout of independent quantum records

Independent erasure events do not guarantee that measuring each record separately uses all the information about a long parity. Nonorthogonal record states permit an exponential improvement in the information of the same terminal data observable. The record measurement, rather than extra preprocessing gates, supplies the improvement.

## Independent site records

Every output cell survives independently with probability $`0\lt\eta\lt1`$. Each cell supplies a record register in state $`\sigma_{\rm s}`$ if it survives or $`\sigma_{\rm l}`$ if it is lost. Both are known, fixed finite-dimensional states, and the conditional record state is the product over sites. Lost data cells are unmarked maximally mixed replacements as in the [imperfect-record model](05-imperfect-erasure-records.md).

For one site write

```math
A=\eta\sigma_{\rm s},\qquad
\tau=A+(1-\eta)\sigma_{\rm l}.
```

The average record on a support of size $`m`$ is $`\tau^{\otimes m}`$ and the all-survive substate is $`A^{\otimes m}`$. For a support's complementary registers, both operators acquire the same factor $`\tau^{\otimes(n-m)}`$. Because the symmetric multiplication equation is solved on these registers by the identity, they do not alter the weight. Thus the exact collective weight of any support of size $`m`$ is

```math
w_m=\mathrm{Tr}(A^{\otimes m} L_m),\qquad
L_m=\mathcal J_{\tau^{\otimes m}}^{-1}(A^{\otimes m}).
```

Choose a basis diagonalizing $`\tau`$ on its support, with eigenvalues $`r_i\gt0`$, and write $`A_{ij}`$ in that basis. Define

```math
\kappa=\sum_{i,j}\frac{|A_{ij}|^2}{\sqrt{r_{i}r_{j}}}.
```

For single-site readout the optimal weight is

```math
w_1=\sum_{i,j}\frac{2|A_{ij}|^2}{r_i+r_j}.
```

Both quantities are strictly positive under the assumed survival rate. The arithmetic–geometric mean inequality gives $`\kappa\ge w_1`$, with strict inequality exactly when $`[A,\tau]\ne0`$. In the noncommuting case there are nonzero matrix elements joining distinct eigenvalues of $`\tau`$.

## Exact finite formula and sharp asymptotic law

Construct a classical random variable $`V`$ as follows: select an ordered pair $`(i,j)`$ with probability $`|A_{ij}|^2/(\kappa\sqrt{r_{i}r_{j}})`$ and set $`V=\log r_i-\log r_j`$. Its law is symmetric because $`A`$ is Hermitian. With independent copies $`V_1,\ldots,V_m`$, the exact finite weight is

```math
w_m=\kappa^m\,
\mathbb E\!\left[\frac{1}{\cosh((V_1+\cdots+V_m)/2)}\right].
```

Indeed the inverse symmetric multiplication in the product eigenbasis has entries $`2/(r_{i_1}\cdots r_{i_m}+r_{j_1}\cdots r_{j_m})`$. Multiplying numerator and denominator by the inverse geometric mean of these two eigenvalues produces precisely the product pair law and the reciprocal hyperbolic cosine above.

If $`[A,\tau]=0`$, then $`V=0`$ almost surely. Otherwise $`V`$ has fixed positive variance and finite third absolute moment. By Berry–Esseen, the probability that $`V_1+\cdots+V_m`$ belongs to any interval of fixed length is $`O(m^{-1/2})`$ uniformly over the interval location. Partition the real line into unit intervals; the suprema of the reciprocal hyperbolic cosine on these intervals sum to a finite constant. This bounds the expectation from above by $`O(m^{-1/2})`$.

For the lower bound, choose a sufficiently large constant $`K`$. The Gaussian mass of the fixed central interval $`[-K,K]`$ for the sum is asymptotic to a constant proportional to $`K/\sqrt m`$. Taking $`K`$ large enough that this constant exceeds the Berry–Esseen error bound gives central probability $`\Omega(m^{-1/2})`$. The reciprocal hyperbolic cosine has a positive constant minimum on the interval, giving the matching order. This argument applies to finite discrete distributions without a lattice assumption.

We obtain the sharp distinction

```math
w_m=\begin{cases}
w_1^m, & [A,\tau]=0,\\
\Theta\!\left(\dfrac{\kappa^m}{\sqrt m}\right),
& [A,\tau]\ne0.
\end{cases}
```

The second equivalence holds for the fixed pair of record states and survival probability as $`m\to\infty`$. Its constants need not be uniform as the pair approaches commuting states. The bounds $`\eta^{2m}\le w_m\le\eta^m`$ from the preceding theorem imply $`\eta^2\le\kappa\le\eta`$. For a perfect flag the weights are $`\eta^m`$; for an identical record in both branches they are $`\eta^{2m}`$.

### What measurement restriction causes the gap?

Consider a receiver which measures each record register separately, with the local POVM allowed to depend on earlier record outcomes and with unrestricted classical storage. Each record is consumed once and the entire flag readout is completed before any data measurement. Afterwards the receiver may perform an arbitrary terminal measurement on the data and all classical reports.

For any single-record POVM, the expected square of the posterior survival probability is at most $`w_1`$. To see this, let $`M_y`$ be its effects, so the posterior is $`\mathrm{Tr}(AM_y)/\mathrm{Tr}(\tau M_y)`$. Since $`A=(\tau L_1+L_1\tau)/2`$, Hilbert–Schmidt Cauchy–Schwarz gives

```math
\frac{\mathrm{Tr}(AM_y)^2}{\mathrm{Tr}(\tau M_y)}
\le \mathrm{Tr}(\tau L_1 M_y L_1).
```

Summing over nonzero-denominator outcomes gives $`\mathrm{Tr}(\tau L_1^2)=w_1`$. The eigenbasis measurement of $`L_1`$ attains equality.

Under adaptive record-only readout, the posterior law of all survival bits given the transcript factors sitewise. This follows by writing the likelihood of the transcript as the product of the local outcome likelihoods at the classical measurement settings chosen in that transcript. For a specified support $`S`$, the posterior probability of joint survival is the product of the individual posteriors on $`S`$. Conditioning in reverse measurement order and using the single-register square bound at every selected site gives a classical terminal weight at most $`w_1^{|S|}`$. Unselected sites can affect the measurement choices but do not change the bound. Independent $`L_1`$ readout attains it.

The [cover and path theorem](05-imperfect-erasure-records.md) applies to the resulting classical report. It follows that this entire restricted receiver, even with arbitrary preprocessing and joint data readout, has terminal weight $`w_1^m`$, whereas the collective record measurement has weight $`w_m`$. For noncommuting records their ratio grows exponentially up to the square-root factor. This compares product and collective record measurements on a matched supplied flag ensemble. It is not a comparison with arbitrary entangling operations that couple each site record to the data before the record measurement.

## A binary pure-record example

Set $`\eta=1/2`$, $`\sigma_{\rm s}=|0\rangle\langle0|`$ and $`\sigma_{\rm l}=|+\rangle\langle+|`$. The eigenvalues of $`\tau`$ are $`r_\pm=(1\pm1/\sqrt2)/2`$. The squared amplitudes of $`|0\rangle`$ in this eigenbasis are also $`r_\pm`$. Substitution gives

```math
w_1=\frac38,\qquad
w_2=\frac7{48},\qquad
\kappa=\frac{1+1/\sqrt2}{4}.
```

The two-site collective weight already exceeds the independent weight $`9/64`$. The larger-support separation is

```math
\frac{w_m}{(3/8)^m}
=\Theta\!\left(
\frac{[2(1+1/\sqrt2)/3]^m}{\sqrt m}
\right).
```

The [finite checker](../verification/check_imperfect_flags.py) computes the weights directly from the inverse symmetric multiplication and from the finite spectral sum.

## Streaming receiver for pure qubit survival records

For binary pure qubit records, let the survival state be $`|s\rangle`$. The substate $`A^{\otimes m}=\eta^m|s\rangle\langle s|^{\otimes m}`$ is supported only in the completely symmetric subspace. The average $`\tau^{\otimes m}`$ preserves this subspace and its complement. The symmetric multiplication equation for $`L_m`$ thus has zero blocks outside the completely symmetric subspace.

In the eigenbasis $`|+\rangle_\tau,|-\rangle_\tau`$ of $`\tau`$, let $`|D_k^m\rangle`$ be the normalized equal sum of strings with $`k`$ occurrences of the second eigenvector. Let $`s_+,s_-`$ be the amplitudes of the survival state. The matrix of the optimal record observable in this basis is explicitly

```math
(L_m)_{kl}=\frac{2\eta^m u_k\overline{u_l}}{r_k+r_l},
\quad
u_k=\sqrt{\binom{m}{k}}s_+^{m-k}s_-^k,
\quad r_k=r_+^{m-k}r_-^k.
```

There are only $`m+1`$ Dicke basis states. The following receiver implements the symmetric projection and its measurement without storing all $`m`$ record qubits.

**First.** Receive the records on the predetermined output support one at a time. Store the symmetric register of the first $`j`$ records in its Dicke basis, using at most $`j+1`$ levels.

**Next.** Combine the next record with the register. For the weight-$`k`$ sector, project onto the combination

```math
|D_k^{j+1}\rangle=
\sqrt{\frac{j+1-k}{j+1}}|D_k^j\rangle|0\rangle
+\sqrt{\frac{k}{j+1}}|D_{k-1}^j\rangle|1\rangle .
```

Omit the absent term at either endpoint. The orthogonal vector within the two-dimensional sector is the lower-spin branch. These rotations give one accept/reject test without resolving $`k`$ in the accepted branch. On acceptance retain the new Dicke label coherently; on rejection score zero.

**Finally.** On final acceptance measure the explicit $`(m+1)\times(m+1)`$ matrix $`L_m`$ in its eigenbasis. Multiply its eigenvalue by the data parity and normalize as in the [all-state score](05-imperfect-erasure-records.md#an-attaining-all-state-measurement).

The full symmetric projection is a nested subprojection of every earlier prefix projection tensored with identities on later qubits. Therefore sequential maximally symmetric tests implement exactly the final symmetric projector on the accepted branch. On the other branches $`L_m`$ is zero. Every attempted trial counts, including early rejections.

At most $`\lceil\log_2(m+1)\rceil`$ qubits of retained Dicke workspace and one incoming flag qubit are needed (with an accept/reject outcome and a classical step counter). A known basis change on each flag precedes the test. The $`j`$th step uses at most order $`j`$ two-level rotations on the known total-weight sectors, and the final measurement basis needs at most order $`m^2`$ two-level rotations. These are ideal finite-dimensional operations and give an abstract $`O(m^2)`$ two-level-rotation count. The construction assumes coherently supplied record qubits, calibrated states, ideal control and terminal workspace; it does not provide a fault-tolerant synthesis or error budget for the exponentially small information scale. The reduction is the symmetric-sector instance of established streaming Schur transforms, not a new Schur transform.

For mixed survival records the other spin sectors can carry signal. The [streaming memory theorem](07-streaming-record-memory.md) keeps all spin sectors available, prices exact saturation, and shows how a narrower band of magnetic coordinates preserves any fixed fraction of the information.

## Consequence for gate scheduling

With independent homogeneous records and ideal gates, monotonicity under support inclusion gives the exact line information $`w_{m_{\min}}`$, where $`m_{\min}=\lceil n/(2d)\rceil`$ for positive pair depth $`d`$ and $`m_{\min}=n`$ at depth zero. The original inward CNOT sweep attains it.

Now take optional gates, each with two-cell depolarizing retention $`\lambda`$ and noiseless idle cells, as in the [noisy line example](02-noisy-circuits.md#example-when-gate-noise-makes-compression-costly). A path ending with weight $`m`$ needs at least $`n-m`$ active gates because each can decrease the weight by at most one. Tiling into $`m`$ blocks and using inward sweeps attains exactly that budget for every $`m_{\min}\le m\le n`$. The two optimized information values are therefore

```math
W_{\rm local}=\max_{m_{\min}\le m\le n}
w_1^m\lambda^{2(n-m)},\qquad
W_{\rm collective}=\max_{m_{\min}\le m\le n}
w_m\lambda^{2(n-m)}.
```

Use the noiseless zero-gate value at $`m=n`$, including $`\lambda=0`$. Classical or commuting records obey the original exact threshold with $`\eta`$ replaced by $`w_1`$. Noncommuting records need not obey that finite threshold because $`w_m`$ is not a pure exponential.

For the binary pure-record example choose $`\lambda^2=2/5`$. Then $`w_1=3/8\lt2/5\lt\kappa`$. The locally measured record favors maximal compression, while with collective readout taking no gates already attains the best exponential information rate. Indeed $`W_{\rm collective}\ge w_n=\Theta(\kappa^n/\sqrt n)`$ and $`W_{\rm collective}\le\kappa^n`$ since $`w_m\le\kappa^m`$. In contrast $`W_{\rm local}\le(2/5)^n`$, so optimal collective measurement has an exponential information advantage even against the optimized local circuit. The no-gate schedule need not be the exact finite-$`n`$ maximizer. The statistical cost is the inverse of these weights times the accuracy and confidence factors. The improvement spends quantum record coherence instead of noisy two-cell gates, with the supplied records and all trials counted.

## Relation to information measures

For the same two states $`\sigma_{\rm s},\tau`$, $`\log(w_m/\eta^{2m})`$ is the measured Rényi divergence of order two for their tensor powers; the posterior-square objective follows by optimizing the classical record measurement. The regularized measured divergence and sandwiched Rényi divergence agree, giving the limiting logarithmic rate $`\log(\kappa/\eta^2)`$. The strict one-copy gap for noncommuting states is also an established result. These results and the symmetric logarithmic derivative machinery are inherited. The finite spectral weight, sharp square-root prefactor here, exact geometry-constrained parity optimization, calibrated all-state score and gate/record scheduling comparison give the specific parity-readout consequences. See [related work](../references/RELATED_WORK.md) for attribution and comparison scope.
