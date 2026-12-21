# Optimal parity readout with noisy gates

A deeper control circuit can put the input parity on fewer output cells. When the control itself is noisy, it also attenuates the signal. For Pauli-diagonal noise, an exact optimization weighs these two effects. A fixed Clifford circuit attains the optimum over all unitaries with the prescribed gate schedule and all joint measurements of the surviving cells.

## Model

Let $`P=Z_1\cdots Z_n`$ be the desired parity. A schedule of $`D`$ layers specifies disjoint two-cell gates within each layer. It may also specify tunable one-cell gates. Unmatched cells without a one-cell gate are idle. Gates act on the supplied data cells. Each layer $`t`$ applies the chosen unitary $`U_t`$, then a known Pauli-diagonal completely positive trace-preserving map $`\mathcal N_t`$. We write

```math
\mathcal N_t(Q)=a_t(Q)Q,\qquad a_t(Q)\in[-1,1]
```

for each Hermitian Pauli string $`Q`$. The attenuation law is fixed for the given schedule and is independent of the unitary choices and the input. Each map can include spatially correlated Pauli errors. The maps compose across layers. Such a map is unital and its Pauli eigenvalues are real, so it has the same eigenvalues in the Heisenberg picture.

After the last noise step, the receiver gets a set $`R`$ of surviving cells and the set's classical label. Its law is independent of the input, the chosen unitaries and any noise events in the circuit. Write $`\pi(S)=\Pr(S\subseteq R)`$. This allows correlations between the terminal loss flags. The noise maps describe unread environments. The pre-loss circuit uses neither auxiliary cells nor intermediate outcome records or resets.

## Exact optimization

A Pauli path is a sequence $`Q_0=P,Q_1,\ldots,Q_D`$. At layer $`t`$, its two labels must meet these rules on each block:

- On each two-cell gate, the restriction is identity on both cells before the gate exactly when it is identity on both cells after the gate.
- On a tunable one-cell gate, identity status is preserved.
- On an idle cell, the Pauli label is unchanged.

Every allowed transition can be realized by local Cliffords. On a two-cell block the Clifford group acts transitively on the nonidentity Pauli labels up to sign. An overall sign is tracked in the final readout.

Let $`\rho_\theta=2^{-n}(I+\theta P)`$ for $`|\theta|\le1`$. Its parity expectation is $`\theta`$. The maximum quantum Fisher information at $`\theta=0`$ for the flagged output is

```math
W_* =
\max_{Q_0=P,\ldots,Q_D}
\pi(\mathrm{supp}Q_D)
\prod_{t=1}^{D}a_t(Q_t)^2 ,
```

where the maximum is over allowed paths. If $`W_*\gt 0`$, an unbiased estimator on arbitrary input states attains single-copy variance $`W_*^{-1}-\langle P\rangle^2`$. Thus $`W_*^{-1}`$ is also the smallest worst-case variance of an unbiased single-copy estimator in this model. If $`W_*=0`$, every permitted circuit gives the same flagged output throughout the family $`\rho_\theta`$.

### Terminal information

Write $`\langle A,B\rangle=2^{-n}\mathrm{Tr}(A^\dagger B)`$ for the normalized Hilbert–Schmidt inner product, and let $`\mathcal C`$ be the noisy control circuit. For each flag set $`R`$, the conditional output of the family is

```math
2^{-|R|}(I_R+\theta H_R),\qquad
H_R=2^{-|R^c|}\mathrm{Tr}_{R^c}\mathcal C(P).
```

The family commutes within each flag block. At $`\theta=0`$ its logarithmic derivative in that block is $`H_R`$, and its quantum Fisher information is $`2^{-|R|}\mathrm{Tr}(H_R^2)`$. The flags have no information by themselves, so the total is the average over $`R`$. In the orthonormal Pauli basis, the normalized partial trace keeps exactly the terms supported in $`R`$. If $`\mathcal C(P)=\sum_Q c_Q Q`$, this gives

```math
F(0)=\sum_Q |c_Q|^2\,\pi(\mathrm{supp}Q).
```

In particular the Fisher quadratic form is diagonal on the output Pauli labels.

### Backward optimization

Set $`w_D(Q)=\pi(\mathrm{supp}Q)`$. For $`t=D,\ldots,1`$, fill a table by

```math
w_{t-1}(A)=\max_{B:\, A\to B\ \mathrm{allowed\ at\ layer}\ t}
a_t(B)^2 w_t(B).
```

To show that this recursion bounds arbitrary unitaries, let the diagonal matrix with entries $`w_t`$ majorize the actual quadratic form for the layers after step $`t`$. Pulling it back through $`\mathcal N_t`$ multiplies the $`B`$ entry by $`a_t(B)^2`$. In the Pauli operator space, conjugation by a gate preserves the one-dimensional identity space and its traceless complement on that gate's block. Conjugation by the entire layer is therefore block unitary in the partition defined by the path rules. On each block, the diagonal form is bounded above by its largest entry times the identity. This upper bound is unchanged by that block's unitary. Thus the pullback is bounded above in positive-semidefinite order by the diagonal form with entries $`w_{t-1}(A)`$.

The terminal form gives the induction base. The initial derivative is the single basis vector $`P`$, so the information is bounded above by $`w_0(P)=W_*`$. This argument takes the maximum of a quadratic form on each invariant subspace. It accounts for coherent superpositions of Pauli labels across layers.

### Attainment and all-state estimator

Trace back any maximizing path and use block Cliffords to implement its transitions. Then $`\mathcal C(P)=LQ_D`$ and $`\mathcal C^\dagger(Q_D)=LP`$, where $`L`$ is the signed product of the path attenuations. The adjoint identity holds because each selected Clifford maps one Pauli exactly to another, and each adjoint noise step multiplies that same Pauli by its eigenvalue.

For $`S=\mathrm{supp}Q_D`$, report zero when the survivor set omits a site of $`S`$. If $`S\subseteq R`$, measure the indicated local Pauli on each of those cells and multiply the signs, giving $`Y`$. The one-shot score is $`Y/[\pi(S)L]`$ on this event. For any input state, the sign has conditional mean $`L\langle P\rangle`$, and the score has second moment $`1/[\pi(S)L^2]=W_*^{-1}`$. This proves unbiasedness and the claimed variance. The information bound and the classical Cramér–Rao inequality on $`\rho_\theta`$ at zero give the converse for unbiased estimators, since any readout has classical information at most the quantum information.

The table is an exact offline calculation. A direct implementation uses exponentially many Pauli labels in general. After compilation, each shot uses the scheduled local Clifford gates, one terminal measurement round, and a classical product of the retained signs.

## Example: when gate noise makes compression costly

Consider a nearest-neighbor line, with at most $`d`$ layers of pair gates. Idle cells are noiseless and gates may be omitted. Each applied gate is followed by independent two-cell depolarization, with Pauli retention $`0\le\lambda\le1`$ on all fifteen nonidentity pair Paulis. Terminal survival is independent and homogeneous with probability $`0\lt \eta\le1`$. Put $`m=n`$ for $`d=0`$ and $`m=\lceil n/(2d)\rceil`$ for $`d\ge1`$.

For a path ending in a string of weight $`w`$, let $`k`$ be the number of applied gates whose pair label is nonidentity along the path. Each such gate reduces the weight by at most one. Thus $`k\ge n-w`$. The backward cone of each final support cell covers at most $`2d`$ input cells when $`d\ge1`$. Their union must cover the support of $`P`$, giving $`w\ge m`$.

For every integer $`w`$ from $`m`$ through $`n`$, tile the line into $`w`$ contiguous blocks of at most $`2d`$ cells when $`d\ge1`$. Work backwards from one central site per block. The first CNOT can spread its support to two adjacent sites, and subsequent layers add at most one site at each end of the growing interval, in parallel. Place the central site to cover the block in $`\lceil b/2\rceil`$ rounds for a block of size $`b\ge2`$. Singletons require no gates. Reverse this schedule to collect the parity and omit every unnecessary gate. Exactly $`n-w`$ gates are used. The depth-zero case uses no gates and has $`w=n`$.

Consequently the optimum over schedules is

```math
W_* = \max_{m\le w\le n} \eta^w \lambda^{2(n-w)}
=
\begin{cases}
\eta^m\lambda^{2(n-m)}, & \lambda^2\ge\eta,\\
\eta^n, & \lambda^2\le\eta .
\end{cases}
```

At equality every allowed $`w`$ is optimal. At $`\lambda=0`$ a circuit with no applied gates incurs no gate attenuation. Comparing squared gate retention with terminal survival decides whether compression helps in this gate-only noise model. Storage noise on idle cells still admits the general path calculation and can change this threshold.

## Detector and control boundaries

If surviving cells are read only in $`Z`$ with independent calibrated sign flips of contrasts $`c_i`$, the terminal weight of a string made of identities and $`Z`$ factors becomes $`\pi(S)\prod_{i\in S}c_i^2`$. The weight of every string containing $`X`$ or $`Y`$ is zero. The first statement follows by Fourier orthogonality of the sign characters around the uniform output distribution. A maximizing path now reads directly in $`Z`$ and the score divides by the corresponding product of contrasts as well.

A reliable intermediate measurement with a retained record can already report the parity before terminal loss. An intermediate reset changes the problem even when its record is unavailable. For a single pair, compute its parity into the second cell, reset the first cell to a known value, and copy the parity into it. Either surviving cell then reveals the parity. That changes the reveal probability from $`\eta`$ to $`1-(1-\eta)^2`$. Pauli-diagonal dephasing with a forgotten record falls within the theorem. A reset, extra initialized cells and input-dependent or reported in-circuit loss require different models.

The same backward recursion applies to unmarked replacement with a calibrated imperfect classical or quantum record, using its [terminal information weight](05-imperfect-erasure-records.md) in place of the survival probability. The [independent-record law](06-collective-record-readout.md#consequence-for-gate-scheduling) explains when this changes the optimal use of optional gates.
