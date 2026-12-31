# Exact streaming memory is set by the spectrum

[Overview](../README.md) · [Starting result](07-streaming-record-memory.md) · [Finite check](../verification/check_record_spectrum.py)

Keep the [one-pass timing and information weight](07-streaming-record-memory.md). Take m independent records with A proportional to a pure projector onto ψ, and use the support of their average τ. List the distinct eigenvalues r of τ whose eigenspaces have nonzero projection of ψ. Let d(k) count distinct products of k members of this list, with repetition and d(0)=1. The minimum number of coherent levels for exact collective weight is d(m−1), with unlimited classical storage.

For h occupied eigenvalues with rationally independent log ratios to the first, d(k) is the number of weak compositions of k into h parts, binomial(k+h−1,h−1). For equally spaced distinct log eigenvalues it is k(h−1)+1. Both laws can occur for valid records. Take diagonal τ of the desired spectrum and a fully supported unit ψ. Choose the positive survival probability below the reciprocal of the expectation of the inverse of τ in ψ. Then τ−A is positive and gives a loss record on normalization.

## A smaller space than the whole symmetric sector

Write S(k) for the span of (τ^(it) ψ) raised to its kth tensor power, over real t. Group the tensor expansion by product eigenvalue. Distinct products give orthogonal nonzero components and distinct exponential frequencies. Linear independence of these exponentials, for instance by taking derivatives at zero, gives dim S(k) = d(k).

The symmetric logarithmic derivative L for the [collective weight](06-collective-record-readout.md) solves (TL+LT)/2 = A raised to tensor power m, with T the m-fold tensor power of τ. In the product-eigenvalue decomposition L vanishes off S(m). In its orthonormal grouped basis L has entries proportional to 2uᵢuⱼ/(rᵢ+rⱼ), where here the rᵢ denote distinct products and uᵢ are positive component norms. The Cauchy matrix is strictly positive definite. Its quadratic form is twice the integral from zero to infinity of the squared modulus of a linear combination of exp(−rᵢt). Thus the support is exactly S(m).

The inclusion S(k+1) ⊂ S(k) ⊗ H permits a sequential test. After each arrival project onto the next span. A failure gives score zero and stops quantum processing. Otherwise isometrically compress the span and keep it. At the last arrival measure L directly. Every nonzero eigenspace of L survives all projections unchanged, while all discarded effects are supported in its kernel. This is an optimal spectral measurement. Appending a fixed eigenvalue embeds the previous product set into the next, so the peak retained dimension is d(m−1).

## Why no branch can do better

For m > 1, refine the penultimate instrument as in the [equality argument](07-streaming-record-memory.md). Each prefix effect E has rank at most the memory dimension and E ⊗ I commutes with L. It therefore preserves S(m). For each unit orbit vector v = τ^(it) ψ the image of its mth tensor power still ends in v and is symmetric. It must be a multiple of that same power. Hence the prefix powers are eigenvectors of E, including possibly with eigenvalue zero. Nearby t have nonzero overlap, so Hermiticity and connectedness force the same eigenvalue along the entire orbit. Completeness gives a nonzero scalar on S(m−1) in some branch, proving the lower bound. Continuous outcomes use densities almost everywhere. A single arrival needs no coherent gap.

This dimension counts only the exact optimum. Near coincidences of products do not merge distinct eigenspaces in this argument, and no precision or approximation guarantee follows.
