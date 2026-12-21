# Parity with imperfect erasure records

A terminal erasure flag can be inaccurate or incomplete. An unmarked replacement by a maximally mixed qubit removes the same Pauli signal as erasure, but the receiver need not know exactly which cells were replaced. A calibrated record of the replacement locations can be classical or quantum. The optimal circuit is still a cover of backward light cones, with a different information weight for each cover.

## Model and record weights

Keep the fixed matching schedule and arbitrary input states of the [terminal erasure model](01-terminal-erasure.md). All preprocessing acts on the supplied data cells. At the terminal step, sample a survivor set $`R`$ with known distribution $`\pi_R`$ independent of the input, gate choices and any in-circuit noise. Trace out each erased cell and replace it with an independent maximally mixed qubit in the same slot, with no additional visible marker. The receiver gets all the output slots and a finite-dimensional record state $`\sigma_R`$ depending only on $`R`$. Given $`R`$, that state is a tensor factor independent of the data. The receiver may perform any joint terminal measurement. The record is part of the supplied terminal interface; it is not an auxiliary initialized cell available to the preprocessing circuit.

Define the average record state and the subnormalized record for survival of a specified support $`S`$:

```math
\tau=\sum_R\pi_R\sigma_R,\qquad
A_S=\sum_{R\supseteq S}\pi_R\sigma_R.
```

All record operators can be restricted to the support of $`\tau`$. On that support define $`\mathcal J_\tau(L)=(\tau L+L\tau)/2`$. It is invertible, and the following operator and weight are well defined:

```math
L_S=\mathcal J_\tau^{-1}(A_S),\qquad
w(S)=\mathrm{Tr}(A_{S}L_{S})=\mathrm{Tr}(\tau L_S^2).
```

To check positivity, the inverse has the integral representation

```math
\mathcal J_\tau^{-1}(A)=2\int_0^\infty e^{-t\tau} A e^{-t\tau}\,dt.
```

In particular $`0\preceq L_S\preceq I`$, since $`0\preceq A_S\preceq\tau`$ and $`\mathcal J_\tau(I)=\tau`$. Write $`q(S)=\Pr(S\subseteq R)`$. Cauchy–Schwarz for the state $`\tau`$, together with $`\mathrm{Tr}(\tau L_S)=q(S)`$ and $`L_S^2\preceq L_S`$, gives

```math
q(S)^2\le w(S)\le q(S).
```

The weight is nonincreasing with support inclusion: if $`S\subseteq T`$, then $`A_T\preceq A_S`$, hence $`L_T\preceq L_S`$. Therefore $`\mathrm{Tr}(A_{T}L_{T})\le\mathrm{Tr}(A_{T}L_{S})\le\mathrm{Tr}(A_{S}L_{S})`$.

### Classical reports

If the supplied record is a classical variable $`Y`$, then $`L_S`$ is diagonal with entries $`b_S(y)=\Pr(S\subseteq R\mid Y=y)`$ on nonzero-probability reports. Consequently

```math
w(S)=\mathbb E[b_S(Y)^2].
```

Perfect reports give $`w(S)=q(S)`$; when no report is available, $`w(S)=q(S)^2`$. Reporting only part of the loss locations may therefore cost substantially more shots than supplying the complete flags. For independent homogeneous site survival probability $`\eta`$ and independent per-site binary reports with false-negative probability $`a`$ for a surviving cell and false-positive probability $`b`$ for a lost cell (where positive means reported survival), the single-cell weight is

```math
\gamma=\eta^2\left[
\frac{(1-a)^2}{\eta(1-a)+(1-\eta)b}
+\frac{a^2}{\eta a+(1-\eta)(1-b)}
\right].
```

Terms with zero denominator are taken as zero. Independence gives $`w(S)=\gamma^{|S|}`$. This includes perfect flags and uninformative flags at the endpoints $`\gamma=\eta`$ and $`\gamma=\eta^2`$.

## Exact information for arbitrary preprocessing

Let $`P=Z^{\otimes n}`$ and consider the hard family $`\rho_\theta=2^{-n}(I+\theta P)`$ for $`|\theta|\le1`$. Allow the preprocessing channel $`\mathcal C`$ to be unitary or to include the known Pauli-diagonal noise of the [noisy circuit model](02-noisy-circuits.md); in either case it is unital. Expand $`\mathcal C(P)=\sum_Q c_QQ`$ in Hermitian Pauli coordinates.

A nonidentity Pauli at an erased cell is annihilated by replacement. Thus the terminal family has the affine form

```math
\omega_\theta=\frac{I}{2^n}\otimes\tau
+\frac{\theta}{2^n}\sum_Q c_QQ\otimes A_{\mathrm{supp}(Q)}.
```

It need not commute between distinct values of $`\theta`$. At zero, its symmetric logarithmic derivative, the Hermitian operator $`H`$ satisfying $`(\omega_0H+H\omega_0)/2=\partial_\theta\omega_\theta`$, is

```math
H=\sum_Q c_QQ\otimes L_{\mathrm{supp}(Q)}.
```

Normalized Pauli orthogonality eliminates all cross terms in $`\mathrm{Tr}(\omega_0H^2)`$. The quantum Fisher information at zero is exactly

```math
F(0)=\sum_Q c_Q^2 w(\mathrm{supp}(Q)).
```

This is the maximum information obtainable by any terminal POVM, including one jointly acting on the data and the quantum record.

**Cover theorem.** Under noiseless unitary preprocessing, every nonzero coefficient of a final Pauli string has a backward light cone covering the original full support, and $`\sum_{Q}c_{Q}^2=1`$. The arguments from [terminal erasure](01-terminal-erasure.md) therefore give the optimal value

```math
W=\max_{S:\,B(S)=[n]} w(S).
```

A cover of largest weight supplies a saturating CNOT circuit. This is an exact optimum over all allowed unitaries and not a bound restricted to Clifford gates.

**Noisy-path theorem.** For the Pauli-diagonal layer noise model, use precisely the allowed Pauli paths and squared layer gains from the [noisy circuit theorem](02-noisy-circuits.md). The terminal quadratic form just derived is diagonal, so the same backward maximization in invariant identity and traceless sectors bounds arbitrary coherent Pauli mixing. Clifford transitions attain the maximum:

```math
W=\max_{Q_0=P,\ldots,Q_D}
w(\mathrm{supp}(Q_D))\prod_{t=1}^D a_t(Q_t)^2.
```

Here $`a_t(Q_t)`$ is the signed attenuation of layer $`t`$. Both formulas preserve the circuit geometry and merely replace the perfect flag weight by the record-dependent weight.

## An attaining all-state measurement

Choose a maximizing Clifford path, and write $`Q`$ for its terminal Pauli, $`S`$ for the support and $`a`$ for its signed gain, so $`\mathcal C^\dagger(Q)=aP`$. If $`W=a^2 w(S)\gt0`$, measure $`Q`$ using local Pauli readout, giving sign $`Z_Q\in\{-1,1\}`$, and independently measure the record in the eigenbasis of $`L_S`$, giving eigenvalue $`\ell\in[0,1]`$. Use score

```math
X=\frac{\ell Z_Q}{a w(S)}.
```

For an arbitrary input $`\rho`$, the conditional data sign mean is $`a\mathrm{Tr}(P\rho)`$ when $`S\subseteq R`$ and zero otherwise. The record eigenvalue has conditional mean $`\mathrm{Tr}(\sigma_R L_S)`$, and the two measurements are independent conditional on $`R`$. Summing over $`R`$ gives

```math
\mathbb E_\rho X=\mathrm{Tr}(P\rho),\qquad
\mathbb E_\rho X^2=\frac{1}{a^2 w(S)}=\frac{1}{W}.
```

The second identity uses $`Z_Q^2=1`$ and the fixed record marginal $`\tau`$. This is an unbiased measurement on every input, not only the hard family. At zero parity bias the Cramér–Rao inequality supplies the converse for any unbiased one-shot score. The saturating measurements do not even require interacting the record with the data, though the converse permits that interaction at the terminal measurement.

## Finite-confidence copy law

The score and the median-of-block-means argument in [estimation](03-estimation.md) give worst-case copy count $`O(\log(1/\delta)/(W\epsilon^2))`$ for accuracy $`\epsilon`$ and failure probability $`\delta`$. The commuting-output relative-entropy proof in that page does not apply directly to arbitrary quantum records. Instead use fidelity, defined here as the root fidelity $`f(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1`$.

Take the two inputs with $`\theta=\pm t`$, $`t=2\epsilon\le1/2`$. Each POVM on a fresh terminal output has probabilities $`p_\pm(x)=p_0(x)\pm t\dot p(x)`$. Positivity throughout the hard family gives $`|\dot p(x)|\le p_0(x)`$ and zero derivative on zero-probability outcomes. Since $`\sqrt{1-z}\ge1-z`$ for $`0\le z\le1`$,

```math
\sum_x\sqrt{p_+(x)p_-(x)}
\ge 1-t^2\sum_{x:\,p_0(x)\gt0}\frac{\dot p(x)^2}{p_0(x)}
\ge 1-t^2W.
```

Fuchs and Caves identify root quantum fidelity with the minimum classical coefficient over POVMs, so the same lower bound holds for each circuit's full terminal output before measurement. It therefore covers noncommuting record states.

Allow arbitrary processing and storage of earlier terminal outputs, including a measurement selecting the next allowed preprocessing circuit as a classical setting. The new output is an independent tensor factor conditional on that setting. Root fidelity multiplies on tensor products, and on classical–quantum direct sums it equals the sum of conditional root fidelities weighted by the geometric means of the corresponding classical probabilities. Appending each fresh factor thus multiplies the current fidelity by at least $`1-t^2W`$; all intervening hypothesis-independent processing can only increase it. The final state of any such protocol on $`N`$ preparations has root fidelity at least $`(1-t^2W)^N`$.

An accurate estimate would distinguish the two hard inputs by its sign. If both errors are at most $`\delta`$, the resulting binary distributions have root fidelity at most $`2\sqrt{\delta(1-\delta)}`$. Monotonicity under the final readout therefore gives

```math
(1-t^2W)^N\le2\sqrt{\delta(1-\delta)}.
```

Since $`t^2W\le1/4`$, taking logarithms shows the matching lower order for $`0\lt\epsilon,\delta\le1/4`$ (including a positive constant at $`\delta=1/4`$). Hence the minimax fixed worst-case copy budget is

```math
N_*(\epsilon,\delta)
=\Theta\!\left(\frac{\log(1/\delta)}{W\epsilon^2}\right).
```

The constants are universal. At $`W=0`$ the hard-family derivative vanishes for every permitted circuit, precluding estimation at any copy count in this regime. The proof permits classically chosen fresh-copy circuits and collective terminal processing of their outputs, but no coherent interaction with earlier outputs before the fresh copy's terminal loss.

The [independent-record result](06-collective-record-readout.md) evaluates these weights and compares collective quantum record measurements with independent ones. In particular, imperfect flags can change which gate depth is optimal.
