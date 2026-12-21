# Estimating parity at fixed confidence

Let $`P=Z^{\otimes n}`$ and $`\mu=\mathrm{Tr}(P\rho)`$ for an arbitrary input state $`\rho`$. Each trial consumes one independent copy, whether or not its erasure pattern permits a parity readout. Write $`p_*`$ for the optimal per-copy information at the center of the [hard family](01-terminal-erasure.md), using the [Pauli-path optimum](02-noisy-circuits.md) when the circuit is noisy. In both cases, an attaining circuit maps the target along one Pauli path to a final string $`Q`$, with calibrated signed gain $`a`$ and support survival probability $`q`$. Thus $`p_*=qa^2`$, with $`a=1`$ for the noiseless CNOT construction.

For $`p_*\gt 0`$ and $`0\lt \epsilon,\delta\leq 1/4`$, the minimax number of copies needed for $`|\widehat\mu-\mu|\leq\epsilon`$ with probability at least $`1-\delta`$ satisfies

```math
N_*(\epsilon,\delta)=\Theta\!\left(\frac{\log(1/\delta)}{p_*\epsilon^2}\right).
```

The constants are universal. The bound applies to fixed worst-case copy budgets. The lower bound permits classical adaptation of each fresh copy's circuit and quantum processing of stored post-loss outputs.

## Achievability for arbitrary input states

Use the same attaining circuit on every copy. On patterns containing the support of $`Q`$, measure its product sign $`Y\in\{-1,1\}`$. The expectation conditional on each such pattern is $`a\mu`$. Restricting to the support preserves the expectation, and each Clifford gate and Pauli-diagonal noise step takes the adjoint path backwards, giving $`\Phi^\dagger(Q)=aP`$ for the pre-erasure channel $`\Phi`$. The erasure pattern is independent of the state, so conditioning on survival changes only the probability of receiving the sign.

Set the score $`X=Y/(qa)`$ on a surviving pattern and $`X=0`$ otherwise. Then

```math
\mathbb E_\rho X=\mu,
\qquad
\mathbb E_\rho X^2=\frac{1}{q a^2}=\frac{1}{p_*}.
```

Use blocks of $`\lceil 8/(p_*\epsilon^2)\rceil`$ scores. Chebyshev's inequality bounds the probability that a block mean differs from $`\mu`$ by more than $`\epsilon`$ by $`1/8`$. With an odd number of blocks at least $`4\log(1/\delta)`$, Hoeffding's inequality gives failure probability at most $`\delta`$ for the median of the block means. This procedure uses product Pauli readout and counts all preparations, including the patterns scored as zero.

## Converse from the flagged output states

Take the two inputs $`\rho_{\pm t}=2^{-n}(I\pm tP)`$ where $`t=2\epsilon\leq 1/2`$. Their parity means are $`\pm t`$. For any allowed pre-erasure circuit, write its output with flags as

```math
\omega_\theta=\bigoplus_R\pi_R\,2^{-|R|}(I_R+\theta B_R),
\qquad B_R=2^{-|R^c|}\mathrm{Tr}_{R^c}\Phi(P).
```

Unitality and positivity give $`-I_R\preceq B_R\preceq I_R`$. Both states use the same flags and commute blockwise. For an eigenvalue $`b`$ of $`B_R`$, their conditional eigenvalues differ by $`2tb/2^{|R|}`$ and the eigenvalue under $`-t`$ is at least $`(1-t)/2^{|R|}`$. The classical inequality $`D(p\Vert q)\leq\sum_i(p_i-q_i)^2/q_i`$ follows from $`\log x\leq x-1`$. Applied in the common eigenbasis it gives

```math
D(\omega_{+t}\Vert\omega_{-t})
\leq\frac{4t^2}{1-t}\sum_R\pi_R 2^{-|R|}\mathrm{Tr}(B_R^2)
\leq 8t^2p_*.
```

The sum is the circuit's quantum Fisher information at $`\theta=0`$. This argument bounds the divergence before any readout measurement, including a collective measurement on multiple post-loss outputs.

To see why classical setting adaptation also obeys the bound, condition on the classical circuit choice for the next copy. The new flagged output is a tensor factor conditioned on that choice, since the fresh input copy and its loss and noise are independent of the stored systems. On a classical–quantum state, appending these conditional factors adds the mean of their relative entropies, weighted by the choice probabilities under $`+t`$. This adds at most $`8t^2p_*`$, even if the classical choice came from a measurement on stored outputs. All processing between applications of the independent per-copy circuits contracts relative entropy. The final transcript therefore has relative entropy at most $`8Nt^2p_*`$. This model includes adaptive single-copy readout and fixed per-copy circuits followed by a collective terminal POVM. It presupposes each fresh copy receives an allowed circuit selected by a classical setting, with no coherent interaction between the fresh copy and stored outputs before its terminal loss.

An estimator with the stated accuracy and confidence yields a sign decision with both error probabilities at most $`\delta`$. Its binary relative entropy is at least $`(1-2\delta)\log[(1-\delta)/\delta]\geq\tfrac14\log(1/\delta)`$. With $`t=2\epsilon`$ this gives $`N\geq\log(1/\delta)/(128p_*\epsilon^2)`$.

## Zero information

At $`p_*=0`$ the sum of squared flagged operators is zero for every allowed circuit. Each $`B_R`$ with $`\pi_R\gt 0`$ vanishes, so the entire hard family has identical flagged outputs. The same identity holds under the stated classical adaptations and collective readout. Parity is then unidentifiable at any copy count in the stated accuracy and confidence range.

With imperfect quantum records, the hard output states can fail to commute. The [imperfect-record estimation theorem](05-imperfect-erasure-records.md#finite-confidence-copy-law) uses root fidelity to recover the same minimax copy order with the updated information weight; it does not assume commutation.
