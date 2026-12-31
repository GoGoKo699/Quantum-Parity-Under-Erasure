# How much of a loss record must stay coherent?

A detector receives one quantum record per output cell. It has to decide how much of each record to keep before the next one arrives. The [collective measurement](06-collective-record-readout.md) can save exponentially many preparations compared with separate measurements. How much coherent storage buys that saving?

## Task and result

Fix a support of $`m`$ cells with independent survival probability $`0\lt\eta\lt1`$. The record is $`\sigma_{\rm s}`$ on survival and $`\sigma_{\rm l}`$ on loss. Write $`A=\eta\sigma_{\rm s}`$ and $`\tau=A+(1-\eta)\sigma_{\rm l}`$. These known states are fixed as $`m`$ grows. Work on the support of $`\tau`$ throughout.

The receiver processes the records once, in arrival order. Across each gap it keeps at most $`D`$ coherent levels and an unrestricted classical transcript. All persistent quantum systems count together. Adaptive instruments and fresh temporary workspace inside each step are allowed. The last step ends in a classical outcome before access to data. Control is ideal. We charge the peak dimension between arrivals, leaving gate synthesis and control precision separate. All attempted trials count.

Let $`W_m(D)`$ be the supremum of the mean squared posterior probability of joint survival, over these receivers. With a final POVM $`\{M_y\}`$ on the stream, the objective is

```math
\sum_y
\frac{\mathrm{Tr}(A^{\otimes m}M_y)^2}
     {\mathrm{Tr}(\tau^{\otimes m}M_y)} .
```

Omit zero-probability outcomes. This is the [information weight](05-imperfect-erasure-records.md) of the resulting classical report. On a fixed parity path with gain $`a`$, the Fisher information at zero bias is the weight times $`a^2`$. Separate measurements give $`W_m(1)=w_1^m`$, and unrestricted readout gives $`w_m`$. Commuting records attain $`w_m`$ by reading each record in their common eigenbasis.

**For a fixed noncommuting qubit pair**, including mixed records, the memory requirement depends on the statistical goal.

| Goal | Coherent levels between arrivals |
| --- | --- |
| Match the limiting exponential rate of $`w_m`$ | Any $`D\to\infty`$ suffices and is necessary |
| Keep any fixed fraction $`f`$ with $`0\lt f\lt1`$ | $`\Theta_f(\sqrt m)`$ |
| Attain $`w_m`$ exactly | Between $`\lfloor m/2\rfloor+1`$ and $`m`$, inclusive |

For pure survival records the exact minimum is $`m`$. In particular, the leading qubit cost falls from $`\log_2 m+O(1)`$ for exact readout to $`\tfrac12\log_2 m+O_f(1)`$ for a fixed fraction.

More precisely, for positive constants depending only on the calibrated pair and survival rate,

```math
c_1 e^{-C_1 m/D^2}
\ \le\ \frac{W_m(D)}{w_m}
\ \le\ C_2 e^{-c_2 m/D^2}.
```

The upper bound on information holds for **any fixed finite record dimension** with noncommuting states. The matching construction here uses qubits. For $`D=o(\sqrt m)`$ the logarithm of the information loss factor is $`\Theta(m/D^2)`$. The prefactors in the display matter near $`D=\sqrt m`$. We give a separate near-optimal construction for every prescribed fraction. Constants need not be uniform near a commuting pair.

## Why small memories lose information

For any subnormalized pair $`0\preceq B\preceq T`$, write $`t_i`$ for the positive eigenvalues of $`T`$ and use its eigenbasis. Define

```math
w(B,T)=\sum_{i,j}\frac{2|B_{ij}|^2}{t_i+t_j},
\qquad
K(B,T)=\sum_{i,j}\frac{|B_{ij}|^2}{\sqrt{t_i t_j}}.
```

The [record observable](06-collective-record-readout.md) realizes $`w`$ as the maximum posterior-square objective with this pair. This follows by solving $`(TL+LT)/2=B`$ and applying Cauchy–Schwarz to each effect. Thus $`w`$ cannot increase through a channel, since any subsequent POVM pulls back to one on the original pair. Both functions add over classical branches and scale linearly under common rescaling. Branch states here include their probabilities. General transcripts use the corresponding integrals of block densities with respect to a common dominating measure.

For a memory with at most $`D`$ levels, positivity gives $`|B_{ij}|^2\le B_{ii}B_{jj}`$. Hence

```math
K(B,T)\le
\left(\sum_i\frac{B_{ii}}{\sqrt{t_i}}\right)^2
\le D\sum_i\frac{B_{ii}^2}{t_i}
\le D\,w(B,T).
```

Apply this inequality inside each classical branch. The number of branches never enters the factor $`D`$.

### A fresh block dilutes the advantage

Set $`\kappa=K(A,\tau)`$. With eigenvalues $`r_i`$ of $`\tau`$, draw a pair $`(I,J)=(i,j)`$ with probability

```math
p_{ij}=\frac{|A_{ij}|^2}{\kappa\sqrt{r_i r_j}},
\qquad V=\ln r_I-\ln r_J.
```

This tilted law weights the entries that contribute to the signal. For independent draws write $`Z_\ell=\sum_{s=1}^{\ell}V_s`$ and $`g(x)=1/\cosh(x/2)`$. The [finite spectral formula](06-collective-record-readout.md#exact-finite-formula-and-sharp-asymptotic-law) gives $`w_\ell=\kappa^\ell\mathbb E g(Z_\ell)`$. Noncommutation makes the variance of $`V`$ positive. The same Berry–Esseen estimate gives

```math
\frac{c}{\sqrt\ell}\le\mathbb E g(Z_\ell)
\le\sup_{x\in\mathbb R}\mathbb E g(Z_\ell+x)
\le\frac{C}{\sqrt\ell}.
```

Indeed every interval of length one has probability at most $`C'/\sqrt\ell`$ uniformly in its location, and the suprema of $`g`$ over successive unit intervals sum to a finite constant. The lower bound uses a sufficiently wide fixed interval about zero.

In the product with any memory pair, fixing a memory matrix entry contributes an extra shift $`\ln t_i-\ln t_j`$ inside $`g`$. Summing over that entry gives

```math
w(B\otimes A^{\otimes\ell},T\otimes\tau^{\otimes\ell})
\le\frac{C}{\sqrt\ell}\,K(B,T)\kappa^\ell .
```

The bound is uniform in the memory state, its small eigenvalues and the transcript. In particular, compress the first $`k=\lfloor m/2\rfloor`$ records into $`D`$ levels per branch. Their total $`K`$ is at most $`D w_k`$. Apply the last inequality to the remaining records and use $`w_j=\Theta(\kappa^j/\sqrt j)`$. This gives $`W_m(D)/w_m\le C'D/\sqrt m`$ for $`m\ge2`$, even with joint processing inside each half.

### Repeated compression

Allow joint processing of each block of $`\ell=\lceil(2CD)^2\rceil`$ records. After the block, the total $`K`$ is at most $`D`$ times the new $`w`$, which cannot exceed the joint $`w`$ before compression. Thus each block multiplies $`K`$ by a factor at most $`\kappa^\ell/2`$.

Start at $`K=1`$ and use $`b=\lfloor m/(2\ell)\rfloor`$ such blocks. Leave the last $`s=m-b\ell\ge m/2`$ records for unrestricted readout. One more application of the shifted estimate gives

```math
W_m(D)\le \frac{C}{\sqrt{s}}\,2^{-b}\kappa^m .
```

Division by $`w_m`$ proves the exponential upper bound. Keeping the last half intact in this argument preserves the square-root prefactor.

## A receiver that keeps a band of counts

For qubits label the eigenvectors of $`\tau`$ by digits 0 and 1. The two digits of a tilted draw have common mean $`\mu=\mathbb E I=\mathbb E J`$. In general this differs from the probability of digit 1 under $`\tau`$. The receiver must keep the counts that carry the **signal**.

At step $`j`$ project the first $`j`$ digits onto Hamming weights $`h`$ satisfying $`|h-j\mu|\le H`$, with $`H`$ a positive integer. The test preserves superpositions within the band. Stop and score zero on rejection. On success at every step use the spectral measurement of the full collective observable $`L_m`$ and score its eigenvalue. Let $`P_j`$ denote the band projectors extended by identities and $`P=\prod_j P_j`$. They all commute.

### Implementing the tests in at most 2H + 1 levels

Use [streaming angular momentum addition](../references/RELATED_WORK.md#coherent-storage-between-records). A prefix of $`j`$ spins decomposes into spin sectors. The sequence of intermediate spin labels fixes the multiplicity index, leaving one magnetic coordinate per allowed Hamming weight in that sector. At each arrival combine the stored spin with the incoming spin-½ particle by a Clebsch–Gordan change of basis, measure the new spin label, and apply the band test. Retain the allowed magnetic coordinates coherently and keep the spin path classically. Missing coordinates may be padded with zeros within a step. The next step needs at most $`2H+1`$ retained levels. The receiver allows all spin sectors for mixed survival records.

To verify the implementation, prefix spin squared is a sum of transpositions plus a scalar. Its spectral projectors commute with later prefix spin projectors, with the current and later count tests, and with $`L_m`$ because $`L_m`$ is permutation invariant. Thus each spin measurement can be moved to the end across all **later** tests and then forgotten. This proves the stated score statistics without commuting a later spin measurement past an earlier band test. In the final spin sector use the compression of each spectral effect of $`L_m`$ to the retained coordinates. These effects sum to the band identity and form a POVM. Diagonalizing the compressed observable instead can change the score distribution.

### Which moments matter?

Let $`Y`$ be the score and $`F`$ the event that all $`m`$ sites survive. For $`S=\mathbb E[Y\,\mathbf 1_F]`$ and $`Q=\mathbb E Y^2`$,

```math
\begin{aligned}
S&=\mathrm{Tr}(A^{\otimes m}P L_m P)\\
 &=\kappa^m\mathbb E\!\left[g(Z_m)\mathbf 1_{\rm band}\right],\\
Q&=\mathrm{Tr}(\tau^{\otimes m}P L_m^2 P)\le w_m .
\end{aligned}
```

The band event means **both** cumulative digit counts of the tilted draws stay in their bands. It appears because $`P`$ restricts both indices of the spectral sum. The bound on $`Q`$ uses commutation of $`P`$ with $`\tau^{\otimes m}`$. In general $`Q`$ differs from $`S`$.

Cauchy–Schwarz applied to the posterior and $`Y`$ gives $`W_m(2H+1)\ge S^2/Q`$. In the [all-state estimator](05-imperfect-erasure-records.md#an-attaining-all-state-measurement), multiply $`Y`$ by the data parity sign and divide by $`a S`$ for a nonzero path gain $`a`$. Conditional independence of records and data given the survival set yields the desired parity mean and second moment $`Q/(a S)^2`$.

For a [mixed-record check](../verification/README.md#streaming-records), take $`\tau=\mathrm{diag}(3/4,1/4)`$ and

```math
A=\frac18\begin{pmatrix}3&1\\1&1\end{pmatrix}.
```

Here $`\eta=1/2`$ and $`\mu\simeq0.306002`$. At $`m=4`$ and $`H=1`$ the accepted strings give $`S\simeq0.00361633`$ and $`Q\simeq0.00528693`$. This narrow band already guarantees over 25% of the collective weight, counting rejected runs.

### Retaining any fixed fraction

Split the tilted draws into two nearly equal halves. Measure the excursions of each centered count from its own starting value within each half. A band failure requires one of these four maximal absolute excursions to exceed $`H/2`$. Each event has probability at most $`2e^{-cH^2/m}`$ by the maximal Hoeffding inequality for independent bounded increments. Equivalently, stop the exponential supermartingale for a centered digit sum at its first crossing and optimize the exponential parameter for each sign.

Condition on the half containing that event. The other half contributes at most $`C/\sqrt m`$ to the conditional expectation of $`g(Z_m)`$ by the uniform shift bound. For $`m\ge2`$ this gives

```math
1-S/w_m\le C'e^{-cH^2/m}.
```

Since $`S^2/Q\ge S^2/w_m`$, choosing $`H`$ of order $`\sqrt{m\ln(C''/\epsilon)}`$ suffices for a fraction $`1-\epsilon`$, for $`0\lt\epsilon\lt1`$. Together with the single-cut bound this proves the fixed-fraction law.

## How much survives in a narrower band?

Take $`H=\min\{\lfloor(D-1)/2\rfloor,\lfloor\sqrt m\rfloor\}`$. First suppose $`H`$ is sufficiently large. In a half of length $`\lfloor m/2\rfloor`$, let $`p`$ be the probability that both centered counts remain within $`H/3`$ of their own starting counts. We claim

```math
p\ge c\,e^{-C m/H^2}.
```

Split the half into chunks of length $`t=\lfloor bH^2\rfloor`$ for a small fixed $`b\gt0`$. Start each full chunk in the box $`[-\sqrt t,\sqrt t]^2`$ around zero and require its endpoint there too. It suffices that each centered increment over the chunk have magnitude at most $`\sqrt t`$ and sign opposite to its initial offset, choosing either sign at zero. All four digit pairs have positive probability because the off-diagonal of $`A`$ is nonzero and $`A`$ is positive semidefinite. The covariance is therefore nonsingular. By the two-dimensional central limit theorem the four sign boxes each have a probability bounded below by a common positive constant for large $`t`$.

The probability that either coordinate moves by more than $`H/4`$ at any point of a chunk is $`O(b)`$ by Kolmogorov's maximal inequality. Choose $`b`$ small enough that subtracting this cost leaves a positive lower bound and $`\sqrt t\le H/12`$. Then take $`H`$ large. Each successful chunk stays in the required band and ends ready for the next one. For the last incomplete chunk impose only the maximal constraint. Multiplying the conditional bounds proves the claim.

Conditional on a good half, the difference of its endpoint counts has a symmetric distribution by exchange of the two walks, supported on $`O(H)`$ integers. Two independent good halves have opposite differences with probability at least $`c/H`$, by summing squared masses. For odd $`m`$ put an additional equal-digit pair between the halves at constant probability cost. The full trajectories stay within $`H`$ because their offsets add to at most $`2H/3+1`$. The final counts agree, so $`Z_m=0`$ and $`g(Z_m)=1`$. Consequently

```math
S\ge c\,\kappa^m p^2/H,
\qquad
\frac{W_m(D)}{w_m}\ge
\left(\frac{S}{w_m}\right)^2
\ge c'\frac{m}{H^2}e^{-C' m/H^2}.
```

This gives the stated lower bound since $`H`$ is comparable to $`\min(D,\sqrt m)`$. For bounded $`D`$ use the separate measurement value $`w_1^m`$ and enlarge the constants. Bounded $`m`$ is absorbed likewise.

Thus even a slowly diverging memory recovers the limiting logarithmic rate. With $`D=o(\sqrt m)`$ the fraction of information still vanishes. A bounded subsequence of $`D`$ forces a strict loss in the rate along that subsequence.

## Exact readout requires more memory

For qubits, retaining every magnetic coordinate after $`j`$ arrivals takes at most $`j+1`$ levels. The last step can measure immediately, so $`m`$ retained levels suffice. We now prove a lower bound on **any receiver attaining equality**. The argument concerns exact saturation, without a stability estimate.

### What an optimal measurement can reveal early

For a nonzero effect $`M`$, the inequality bounding its contribution follows by taking the real part of the Hilbert–Schmidt inner product of

```math
M^{1/2}(\tau^{\otimes m})^{1/2}
\quad\text{and}\quad
M^{1/2}L_m(\tau^{\otimes m})^{1/2}
```

and applying Cauchy–Schwarz. Attaining $`w_m`$ requires equality for every effect with positive probability. Since the reference state has full rank on the specified support, $`M^{1/2}L_m=xM^{1/2}`$ for a real $`x`$. Each effect is supported in one eigenspace of $`L_m`$.

At a cut after $`k`$ records refine the prefix instrument to a single Kraus map $`K_y`$ per classical branch, retaining the extra index classically. The refinement preserves optimality, since ignoring the extra index recovers the original outcome and the collective optimum is an upper bound. Sum the final effects descending from branch $`y`$. For $`E_y=K_y^\dagger K_y`$ we obtain

```math
[E_y\otimes I,L_m]=0,\qquad
\mathrm{rank}(E_y)\le D,\qquad
\sum_y E_y=I.
```

For continuous outcomes the same statements hold for almost every density, with completeness by integration.

### A balanced cut

Take $`k=\lfloor m/2\rfloor\ge1`$. The symmetric-prefix projection commutes with $`L_m`$ by permutation invariance. Thus the compression of $`E_y`$ to this prefix subspace commutes with each suffix matrix block of the compressed $`L_m`$.

Write $`q=r_1/r_0\ne1`$ and $`R=\tau^{-1/2}A\tau^{-1/2}`$. Rephase the basis so that all four entries of $`R`$ are strictly positive. Let $`B`$ be the matrix of $`R^{\otimes k}`$ in the normalized symmetric Dicke basis indexed by weights $`0,\ldots,k`$. All entries of $`B`$ are positive. The spectral formula for $`L_m`$ multiplies an entry of $`R^{\otimes m}`$ by $`g`$ of the log eigenvalue ratio. Fixing two suffix strings and dividing by the corresponding positive suffix entry leaves matrices

```math
(C_z)_{ij}=B_{ij}\,g((i-j+z)\ln q).
```

Every signed suffix weight difference $`z=-k,\ldots,k`$ occurs since the suffix length is at least $`k`$. For $`d=i-j`$, the coefficient array has entries

```math
g((d+z)\ln q)=\frac{2q^{z/2}q^{-d/2}}{q^z+q^{-d}}.
```

After row and column scaling this is a square Cauchy matrix with distinct positive parameters in each list. It is invertible. Indeed, a vanishing combination of its columns gives a rational function with at most $`2k`$ numerator degree and $`2k+1`$ distinct zeros. Its residues must all vanish.

Linear combinations therefore isolate each diagonal of $`B`$, including its weighted one-step shift and adjoint. An operator commuting with both acts by a scalar on the one-dimensional kernel of the backward shift, and hence by that same scalar along the entire ladder since all step weights are nonzero. The compressed $`E_y`$ is scalar. Completeness gives a branch with positive scalar, so $`D\ge k+1`$. For $`m=1`$ no gap is required and the one-level convention suffices.

### Pure survival records

When $`A`$ has rank one, the [Dicke matrix](06-collective-record-readout.md#streaming-receiver-for-pure-qubit-survival-records) of $`L_m`$ is a Cauchy matrix with nonzero diagonal scalings. The two components of the survival vector are nonzero by noncommutation, and the eigenvalue products indexed by weight are distinct. Thus the support of $`L_m`$ is exactly the fully symmetric subspace.

Now $`E_y\otimes I`$ preserves that subspace at every cut $`k\lt m`$. Applied to $`v^{\otimes m}`$ it leaves the last factor equal to $`v`$. Symmetry forces the image to be a multiple of $`v^{\otimes m}`$, including the possible zero image. Hence every $`v^{\otimes k}`$ is an eigenvector of $`E_y`$. Nonorthogonal eigenvectors of a Hermitian operator have the same eigenvalue, and any two unit vectors can be joined through a vector overlapping both. These powers span the symmetric prefix, so the scalar argument at $`k=m-1`$ forces $`D\ge m`$.

The exact and approximate thresholds apply to a calibrated record measured before any data access. A receiver coupling incoming records to a persistent data register has a different memory budget. The [finite checks](../verification/README.md#streaming-records) test the moment identity, the distinction between score moments, and the balanced-cut commutant.

## Exact streaming memory is set by the spectrum

For a pure survival record in any finite dimension, the exact streaming memory equals the number of distinct length-(m−1) products of occupied eigenvalues of the average record. Equal spacings of the logarithms can lower a polynomial memory cost to a linear one. See the [derivation and assumptions](record-spectrum.md).
