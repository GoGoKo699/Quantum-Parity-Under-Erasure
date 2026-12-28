"""Finite cross-checks for science/07-streaming-record-memory.md.

Use full matrices for small streams. The probability recursion acts only on
classical pairs of counts and does not use the matrices of the spin tests.
"""

from collections import defaultdict
from functools import reduce

import numpy as np


T = np.diag([3 / 4, 1 / 4])
A = np.array([[3, 1], [1, 1]]) / 8
R = T.diagonal()
TILTED = A**2 / np.sqrt(np.outer(R, R))
KAPPA = TILTED.sum()
TILTED /= KAPPA
MU = TILTED[1].sum()


def power(matrix, m):
    return reduce(np.kron, [matrix] * m)


def sld(a, t):
    """Solve the symmetric multiplication equation in the full basis."""
    values, rotation = np.linalg.eigh(t)
    entries = 2 * (rotation.T @ a @ rotation) / np.add.outer(values, values)
    result = rotation @ entries @ rotation.T
    np.testing.assert_allclose((t @ result + result @ t) / 2, a, atol=1e-13)
    return result


def digits(m):
    return (np.arange(2**m)[:, None] >> np.arange(m - 1, -1, -1)) & 1


def spin_projectors(bits, j):
    """Build prefix spin squared from swaps on the raw tensor product."""
    n, m = bits.shape
    identity = np.eye(n)
    spin_squared = (3 * j / 4) * identity
    for left in range(j):
        for right in range(left):
            flip = bits[:, left] ^ bits[:, right]
            swap = np.arange(n) ^ (flip << (m - 1 - left)) ^ (flip << (m - 1 - right))
            spin_squared += identity[swap] - identity / 2

    values, basis = np.linalg.eigh(spin_squared)
    projectors = []
    for twice_spin in range(j % 2, j + 1, 2):
        spin = twice_spin / 2
        block = basis[:, np.isclose(values, spin * (spin + 1))]
        projectors.append(block @ block.T)
    np.testing.assert_allclose(sum(projectors), identity, atol=1e-12)
    return projectors


def simulate(m, band, a, t, observable):
    """Measure each prefix spin, then accept the allowed count window."""
    bits = digits(m)
    signal = a.copy()
    reference = t.copy()
    for j in range(1, m + 1):
        projectors = spin_projectors(bits, j)
        keep = np.abs(bits[:, :j].sum(axis=1) - MU * j) <= band
        mask = np.outer(keep, keep)
        signal = mask * sum(p @ signal @ p for p in projectors)
        reference = mask * sum(p @ reference @ p for p in projectors)
    cross = np.trace(signal @ observable)
    second = np.trace(reference @ observable @ observable)
    return cross, second


def count_recursion(m, band):
    """Sum the restricted spectral expression with two tilted walks."""
    counts = {(0, 0): 1.0}
    for j in range(1, m + 1):
        next_counts = defaultdict(float)
        for (x, y), prob in counts.items():
            for (a, b), mass in np.ndenumerate(TILTED):
                if max(abs(x + a - j * MU), abs(y + b - j * MU)) <= band:
                    next_counts[x + a, y + b] += prob * mass
        counts = next_counts
    log_ratio = np.log(R[1] / R[0])
    return KAPPA**m * sum(
        p / np.cosh((x - y) * log_ratio / 2) for (x, y), p in counts.items()
    )


def commutator_rank(m, observable):
    """Calculate the dimension lost to the full set of suffix commutators."""
    k = m // 2
    suffix = 2 ** (m - k)
    dicke = np.zeros((2**k, k + 1))
    dicke[np.arange(2**k), digits(k).sum(axis=1)] = 1
    dicke /= np.linalg.norm(dicke, axis=0)
    blocks = observable.reshape(2**k, suffix, 2**k, suffix)
    identity = np.eye(k + 1)
    rows = []
    for u in range(suffix):
        for v in range(suffix):
            matrix = dicke.T @ blocks[:, u, :, v] @ dicke
            rows.append(np.kron(matrix, identity) - np.kron(identity, matrix.T))
    return np.linalg.matrix_rank(np.vstack(rows), tol=1e-11)


def check(m):
    a, t = power(A, m), power(T, m)
    observable = sld(a, t)
    weight = np.trace(a @ observable)
    cross, second = simulate(m, 1, a, t, observable)
    np.testing.assert_allclose(cross, count_recursion(m, 1), rtol=1e-11, atol=1e-14)
    np.testing.assert_allclose(count_recursion(m, m), weight, rtol=1e-11, atol=1e-14)
    np.testing.assert_allclose(simulate(m, m, a, t, observable), [weight] * 2, atol=1e-13)
    assert 0 < cross < second < weight
    assert second - cross > 1e-5
    rank = commutator_rank(m, observable)
    assert rank == (m // 2 + 1) ** 2 - 1

    # A commuting pair does not force scalar prefix effects.
    commuting = sld(power(np.diag(np.diag(A)), m), t)
    assert commutator_rank(m, commuting) < rank
    # For pure survival every symmetric direction has positive weight.
    pure = np.sqrt(R / 2)
    pure_observable = sld(power(np.outer(pure, pure), m), t)
    assert np.linalg.matrix_rank(pure_observable, tol=1e-11) == m + 1
    print(
        f"m={m} w={weight:.10f} S={cross:.10f} Q={second:.10f} "
        f"fraction>={cross**2 / (weight * second):.6f} rank={rank}"
    )


if __name__ == "__main__":
    assert min(np.linalg.eigvalsh(A)) > 0 and min(np.linalg.eigvalsh(T - A)) > 0
    print(f"Tilted mean = {MU:.10f}")
    for length in (4, 5, 6):
        check(length)
