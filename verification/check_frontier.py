from itertools import product
from math import ceil

import numpy as np


PAULIS = (
    np.eye(2),
    np.array([[0, 1], [1, 0]]),
    np.array([[0, -1j], [1j, 0]]),
    np.diag([1, -1]),
)
HADAMARD = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
TO_Z = (np.eye(2), HADAMARD, HADAMARD @ np.diag([1, -1j]), np.eye(2))
SWAP = np.eye(4)[:, (0, 2, 1, 3)]
CNOT = np.eye(4)[:, (0, 1, 3, 2)]


def matchings(n):
    for mask in range(1 << (n - 1)):
        if not mask & (mask << 1):
            yield tuple(i for i in range(n - 1) if mask >> i & 1)


def forward_supports(n, schedule):
    states = {(1 << n) - 1}
    for layer in schedule:
        for i in layer:
            pair = 3 << i
            states = {
                (state & ~pair) | (replacement << i)
                for state in states
                for replacement in ((1, 2, 3) if state & pair else (0,))
            }
    return states


def covers_all(n, support, schedule):
    for layer in reversed(schedule):
        for i in layer:
            pair = 3 << i
            if support & pair:
                support |= pair
    return support == (1 << n) - 1


def exhaustive_check():
    count = 0
    for n in range(1, 7):
        for depth in range(4):
            minimum = n
            for schedule in product(tuple(matchings(n)), repeat=depth):
                feasible = forward_supports(n, schedule)
                assert feasible == {s for s in range(1 << n) if covers_all(n, s, schedule)}
                minimum = min(minimum, min(s.bit_count() for s in feasible))
                count += 1
            assert minimum == (n if depth == 0 else ceil(n / (2 * depth)))
    return count


def kron_all(matrices):
    result = np.ones((1, 1), dtype=complex)
    for matrix in matrices:
        result = np.kron(result, matrix)
    return result


def pauli_word(label):
    return kron_all(PAULIS[i] for i in label)


def support_mask(label):
    return sum(1 << i for i, letter in enumerate(label) if letter)


def haar_matrix(rng, dimension):
    z = rng.normal(size=(dimension, dimension)) + 1j * rng.normal(size=(dimension, dimension))
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))


def noisy_check():
    n = 3
    labels = list(product(range(4), repeat=n))
    basis = np.array([pauli_word(label) for label in labels])
    survival = np.array([.92, .81, .75])
    schedule = (0, 1, 0)
    gain = np.array([.89, .74, .97])
    terminal = np.array([np.prod(survival[np.array(label) != 0]) for label in labels])
    max_qfi = 0
    expected = terminal.copy()
    for edge, factor in reversed(list(zip(schedule, gain))):
        groups = {}
        for j, label in enumerate(labels):
            key = (label[:edge] + label[edge + 2:], any(label[edge:edge + 2]))
            groups.setdefault(key, []).append(j)
        for (_, active), indices in groups.items():
            expected[indices] = max(expected[indices]) * (factor ** 2 if active else 1)
    bound = expected[labels.index((3, 3, 3))]
    rng = np.random.default_rng(5734)
    for _ in range(120):
        op = basis[labels.index((3, 3, 3))]
        for edge, factor in zip(schedule, gain):
            u2 = haar_matrix(rng, 4)
            u = embed_pair(u2, edge, n)
            op = u @ op @ u.conj().T
            coeffs = np.einsum("kij,ji->k", basis, op).real / (2 ** n)
            for j, label in enumerate(labels):
                if any(label[edge:edge + 2]):
                    coeffs[j] *= factor
            op = np.einsum("k,kij->ij", coeffs, basis)
        value = np.dot(terminal, coeffs ** 2)
        max_qfi = max(max_qfi, value)
        assert value <= bound + 1e-12
    return float(bound), float(max_qfi)


def embed_pair(matrix, left, n):
    return kron_all((np.eye(2**left), matrix, np.eye(2 ** (n - left - 2))))


def local_clifford(source, target):
    def reduce_to_zi(label):
        rotation = kron_all(TO_Z[i] for i in label)
        first, second = label
        if first and second:
            return SWAP @ CNOT @ rotation
        if second:
            return SWAP @ rotation
        return rotation

    assert any(source) == any(target)
    return reduce_to_zi(target).conj().T @ reduce_to_zi(source)


def trace_lost(operator, survivor, n):
    tensor = operator.reshape((2,) * (2 * n))
    rank = n
    for site in reversed(range(n)):
        if not survivor & (1 << site):
            tensor = np.trace(tensor, axis1=site, axis2=site + rank)
            rank -= 1
    return tensor.reshape(2**rank, 2**rank)


def correlated_attainment_check():
    n = 3
    start = (3, 3, 3)
    pair_labels = tuple(product(range(4), repeat=2))
    # Bit i of a flag says whether cell i survived. The all-surviving flag has
    # zero probability and the other flags do not factor across cells.
    flags = np.array([1, 3, 1, 4, 2, 1, 4, 0]) / 16
    biased_layers = (
        (0, {(0, 0): 0.80, (1, 0): 0.13, (1, 1): 0.07}),
        (1, {(0, 0): 0.80, (0, 2): 0.13, (2, 3): 0.07}),
        (0, {(0, 0): 0.75, (2, 0): 0.17, (0, 3): 0.08}),
    )
    layers = [
        (left, {error: 0.95 * errors.get(error, 0) + 0.05 / 16 for error in pair_labels})
        for left, errors in biased_layers
    ]

    def survive(label):
        support = support_mask(label)
        return sum(prob for flag, prob in enumerate(flags) if flag & support == support)

    # Enumerate complete paths rather than propagating backward maxima.
    paths = [((start,), 1.0)]
    for left, errors in layers:
        extended = []
        for path, gain in paths:
            before = path[-1]
            for local in pair_labels:
                if any(local) != any(before[left : left + 2]):
                    continue
                attenuation = sum(
                    p * (-1) ** sum(a != 0 and b != 0 and a != b for a, b in zip(local, error))
                    for error, p in errors.items()
                )
                after = before[:left] + local + before[left + 2 :]
                extended.append((path + (after,), gain * attenuation))
        paths = extended
    path, gain = max(paths, key=lambda item: item[1] ** 2 * survive(item[0][-1]))
    target = path[-1]
    expected = gain**2 * survive(target)

    # Compile one maximizing path and implement each channel directly as a
    # random-unitary mixture, without a Pauli transfer matrix.
    circuit = []
    for layer, (left, errors) in enumerate(layers):
        before = path[layer][left : left + 2]
        after = path[layer + 1][left : left + 2]
        unitary = embed_pair(local_clifford(before, after), left, n)
        channel = [(p, embed_pair(pauli_word(error), left, n)) for error, p in errors.items()]
        circuit.append((unitary, channel))

    def evolve(operator):
        for unitary, channel in circuit:
            rotated = unitary @ operator @ unitary.conj().T
            operator = sum(p * error @ rotated @ error for p, error in channel)
        return operator

    evolved_parity = evolve(pauli_word(start))
    assert np.allclose(evolved_parity, gain * pauli_word(target), atol=1e-12, rtol=0)
    observed = 0.0
    for flag, probability in enumerate(flags):
        output_dimension = 2 ** flag.bit_count()
        reduced = trace_lost(evolved_parity, flag, n) * output_dimension / (2**n)
        observed += probability * np.trace(reduced @ reduced).real / output_dimension
    assert abs(observed - expected) < 1e-12

    rng = np.random.default_rng(1934)
    vector = rng.normal(size=2**n) + 1j * rng.normal(size=2**n)
    rho = np.outer(vector, vector.conj()) / np.vdot(vector, vector)
    output = evolve(rho)
    score_mean = 0.0
    for flag, probability in enumerate(flags):
        if flag & support_mask(target) == support_mask(target):
            readout = pauli_word([letter for i, letter in enumerate(target) if flag & (1 << i)])
            score_mean += probability * np.trace(readout @ trace_lost(output, flag, n)).real
    score_mean /= gain * survive(target)
    input_mean = np.trace(pauli_word(start) @ rho).real
    assert abs(score_mean - input_mean) < 1e-12
    return len(paths), observed, abs(score_mean - input_mean)


if __name__ == "__main__":
    print("Matching schedules checked:", exhaustive_check())
    bound, random_max = noisy_check()
    print(f"Noisy three-cell optimum: {bound:.12f}")
    print(f"Largest value among 120 non-Clifford circuits: {random_max:.12f}")
    paths, observed, score_error = correlated_attainment_check()
    print(f"Anisotropic-noise paths enumerated: {paths}")
    print(f"Compiled QFI with correlated terminal flags: {observed:.12f}")
    print(f"Absolute parity-score bias in the direct simulation: {score_error:.2e}")
