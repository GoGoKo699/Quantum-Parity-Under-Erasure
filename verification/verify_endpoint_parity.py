#!/usr/bin/env python3
"""Verify endpoint and unrestricted weak sign-parity Fisher information.

The matrices use the X-eigenbasis, so the physical signed Z rotations
become signed X rotations acting on |0>. This script requires NumPy.
"""

from itertools import product
from math import comb

import numpy as np


IDENTITY = np.eye(2, dtype=complex)
PAULI_Y = np.array([[0, -1j], [1j, 0]])
CNOT = np.eye(4, dtype=complex)[[0, 1, 3, 2]]
SWAP = np.eye(4, dtype=complex)[[0, 2, 1, 3]]
RZ_QUARTER_TURN = np.diag(np.exp(np.array([-1j, 1j]) * np.pi / 4))
COMPRESSION = CNOT @ np.kron(IDENTITY, RZ_QUARTER_TURN)
PSI_PLUS = np.array([0, 1, 1, 0]) / np.sqrt(2)
RARE_PAIR_EVENT = np.outer(PSI_PLUS, PSI_PLUS) + np.diag([0, 0, 0, 1])
Y_PLUS_EVENT = (IDENTITY + PAULI_Y) / 2


def tensor_product(factors):
    result = np.array(1)
    for factor in factors:
        result = np.kron(result, factor)
    return result


def pair_operator(operator, left, length):
    return tensor_product([IDENTITY] * left + [operator] + [IDENTITY] * (length - left - 2))


def endpoint_event(length, clifford):
    circuit = np.eye(2**length, dtype=complex)
    stop_left = -1 if clifford else 0
    for left in range(length - 2, stop_left, -1):
        circuit = pair_operator(COMPRESSION, left, length) @ circuit

    if clifford:
        output_event = tensor_product([Y_PLUS_EVENT] + [IDENTITY] * (length - 1))
    else:
        output_event = pair_operator(RARE_PAIR_EVENT, 0, length)
    return circuit.conj().T @ output_event @ circuit


def sign_ensemble(theta, length):
    dimension = 2**length
    baseline = np.zeros((dimension, dimension), dtype=complex)
    tangent = np.zeros_like(baseline)
    for signs in product((-1, 1), repeat=length):
        probe = tensor_product([
            np.array([np.cos(theta / 2), -1j * sign * np.sin(theta / 2)])
            for sign in signs
        ])
        density = np.outer(probe, probe.conj()) / dimension
        baseline += density
        tangent += np.prod(signs) * density
    return baseline, tangent


def binary_fisher(event, baseline, tangent):
    probability = np.trace(event @ baseline).real
    derivative = np.trace(event @ tangent).real
    return probability, derivative, derivative**2 / (probability * (1 - probability))


def sld_readout_fisher(baseline, tangent):
    eigenvalues, basis = np.linalg.eigh(baseline)
    tangent_in_basis = basis.conj().T @ tangent @ basis
    sld = 2 * tangent_in_basis / (eigenvalues[:, None] + eigenvalues[None, :])
    _, readout_basis = np.linalg.eigh(sld)
    readout_basis = basis @ readout_basis
    probabilities = np.diag(readout_basis.conj().T @ baseline @ readout_basis).real
    derivatives = np.diag(readout_basis.conj().T @ tangent @ readout_basis).real
    return np.sum(derivatives**2 / probabilities)


def unrestricted_formula(theta, length):
    t = np.sin(theta / 2)**2
    u = t * (1 - t)
    pair_fisher = 0.0
    for weight in range((length + 1) // 2):
        pair_probability = (
            (1 - t)**(length - weight) * t**weight
            + (1 - t)**weight * t**(length - weight)
        )
        pair_fisher += comb(length, weight) / pair_probability
    return 4 * u**length * pair_fisher


def low_state_eigenvalues(left, right, bridge):
    evolution = pair_operator(bridge, 2, 5) @ (
        pair_operator(left, 1, 5) @ pair_operator(right, 3, 5)
    )
    low_state_covariance = np.zeros((4, 4), dtype=complex)
    for input_index in (0, 1, 2, 4, 8):
        # The first bit stays zero, and the last two bits are traced out.
        amplitudes = evolution[:16, input_index].reshape(4, 4)
        low_state_covariance += amplitudes @ amplitudes.conj().T
    return np.linalg.eigvalsh(low_state_covariance)[::-1]


def random_unitary(rng):
    gaussian = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
    unitary, _ = np.linalg.qr(gaussian)
    return unitary


def main():
    np.testing.assert_allclose(
        COMPRESSION @ np.kron(PAULI_Y, PAULI_Y) @ COMPRESSION.conj().T,
        -np.kron(PAULI_Y, IDENTITY),
        atol=1e-15,
    )

    for length in (3, 5):
        for theta in (0.1, 0.31, 0.78):
            baseline, tangent = sign_ensemble(theta, length)
            endpoint = binary_fisher(endpoint_event(length, False), baseline, tangent)
            clifford = binary_fisher(endpoint_event(length, True), baseline, tangent)
            unrestricted = sld_readout_fisher(baseline, tangent)
            sine = np.sin(theta)
            np.testing.assert_allclose(endpoint[0], np.sin(theta / 2)**2, rtol=1e-10)
            np.testing.assert_allclose(abs(endpoint[1]), sine**length / 4, rtol=1e-10)
            np.testing.assert_allclose(endpoint[2], sine**(2 * length - 2) / 4, rtol=1e-10)
            np.testing.assert_allclose(clifford[2], sine**(2 * length), rtol=1e-10)
            np.testing.assert_allclose(unrestricted, unrestricted_formula(theta, length), rtol=1e-10)
            print(
                f"k={length} theta={theta:.2f} endpoint={endpoint[2]:.12g} "
                f"Clifford={clifford[2]:.12g} unrestricted={unrestricted:.12g}"
            )

    two_qubit_identity = np.eye(4)
    rng = np.random.default_rng(607)
    third_eigenvalues = []
    for _ in range(100):
        left, right, bridge = [random_unitary(rng) for _ in range(3)]
        third_eigenvalues.extend([
            low_state_eigenvalues(left, right, bridge)[2],
            low_state_eigenvalues(left, two_qubit_identity, SWAP)[2],
        ])
    assert min(third_eigenvalues) > 1e-10
    print(f"Smallest sampled third low-state eigenvalue: {min(third_eigenvalues):.12g}")
    print("All numerical checks passed.")


if __name__ == "__main__":
    main()
