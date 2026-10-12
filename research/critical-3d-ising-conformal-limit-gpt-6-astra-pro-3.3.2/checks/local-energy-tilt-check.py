"""Finite ferromagnetic regression for the local energy tilt proof.

This checks identities and finite inequalities, never a critical limit.
Run with: uv run checks/local-energy-tilt-check.py
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np


def expectation_law(spin: np.ndarray, coupling: np.ndarray):
    energy = np.einsum("bi,ij,bj->b", spin, coupling, spin) / 2
    weight = np.exp(energy - energy.max())
    return weight / weight.sum()


def covariance(spin: np.ndarray, probability: np.ndarray):
    return spin.T @ (probability[:, None] * spin)


def log_laplace(probability: np.ndarray, variable: np.ndarray, amplitude: float):
    exponent = amplitude * variable
    shift = exponent.max()
    return float(shift + np.log(probability @ np.exp(exponent - shift)))


def main():
    rng = np.random.default_rng(103)
    vertex = list(itertools.product(range(2), repeat=3))
    edge = [
        (i, j)
        for i in range(8)
        for j in range(i)
        if sum(abs(a - b) for a, b in zip(vertex[i], vertex[j])) == 1
    ]
    spin = np.array(list(itertools.product((-1.0, 1.0), repeat=8)))
    result = []
    for case in range(12):
        coupling = np.zeros((8, 8))
        energy_matrix = np.zeros((8, 8))
        for i, j in edge:
            coupling[i, j] = coupling[j, i] = rng.uniform(0.02, 0.8)
            energy_matrix[i, j] = energy_matrix[j, i] = rng.uniform(0, 1) / 8
        probability = expectation_law(spin, coupling)
        gram = covariance(spin, probability)
        eigenvalue, eigenvector = np.linalg.eigh(gram)
        gram_root = (eigenvector * np.sqrt(np.maximum(eigenvalue, 0))) @ eigenvector.T
        gaussian_matrix = gram_root @ energy_matrix @ gram_root
        gaussian_eigenvalue = np.linalg.eigvalsh(gaussian_matrix)
        trace = float(np.trace(energy_matrix @ gram @ energy_matrix @ gram))
        energy = np.einsum("bi,ij,bj->b", spin, energy_matrix, spin) / 2
        center = energy - probability @ energy
        replica = spin @ energy_matrix @ spin.T
        pair_probability = probability[:, None] * probability[None, :]
        replica_second = float(np.sum(pair_probability * replica**2))
        replica_fourth = float(np.sum(pair_probability * replica**4))
        gaussian_fourth = float(3 * trace**2 + 6 * np.sum(gaussian_eigenvalue**4))
        amplitude = 0.1 / np.sqrt(trace)
        tilted_weight = probability * np.exp(amplitude * center)
        tilted_probability = tilted_weight / tilted_weight.sum()
        density = tilted_probability / probability
        chi_square = float(probability @ (density - 1) ** 2)
        tilted_gram = covariance(spin, tilted_probability)
        tilted_trace = float(np.trace(energy_matrix @ tilted_gram @ energy_matrix @ tilted_gram))
        reset_budget = float(3 * trace * np.sqrt(2 * chi_square + chi_square**2))
        product_density = density[:, None] * density[None, :]
        product_chi_square = float(np.sum(pair_probability * (product_density - 1) ** 2))
        gaussian_log_mgf = float(
            -amplitude * np.trace(gaussian_matrix) / 2
            -np.log1p(-amplitude * gaussian_eigenvalue).sum() / 2
        )
        actual_log_mgf = log_laplace(probability, center, amplitude)
        chi_identity = np.expm1(
            log_laplace(probability, center, 2 * amplitude) - 2 * actual_log_mgf
        )
        tolerance = 2e-11
        assert abs(replica_second - trace) < tolerance
        assert replica_fourth <= gaussian_fourth + tolerance
        assert gaussian_fourth <= 9 * trace**2 + tolerance
        assert abs(product_chi_square - (2 * chi_square + chi_square**2)) < tolerance
        assert abs(tilted_trace - trace) <= reset_budget + tolerance
        assert actual_log_mgf <= gaussian_log_mgf + tolerance
        assert abs(chi_square - chi_identity) < tolerance
        assert gaussian_eigenvalue.min() < 0  # A positive-entry energy matrix need not be PSD.
        result.append({
            "case": case,
            "spin_configuration_count": len(spin),
            "replica_configuration_count": len(spin) ** 2,
            "trace": trace,
            "replica_fourth_over_nine_trace_squared": replica_fourth / (9 * trace**2),
            "absolute_trace_increment_over_reset_budget": abs(tilted_trace - trace) / reset_budget,
            "chi_square": chi_square,
            "centered_log_mgf": actual_log_mgf,
            "gaussian_centered_log_mgf_upper": gaussian_log_mgf,
            "gaussian_matrix_minimum_eigenvalue": float(gaussian_eigenvalue.min()),
        })
    report = {
        "scope": "Finite 2x2x2 nearest-neighbor ferromagnets; checks identities and inequalities only.",
        "seed": 103,
        "case_count": len(result),
        "all_assertions_passed": True,
        "case": result,
    }
    destination = Path(__file__).with_name("local-energy-tilt-check.json")
    destination.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({
        "all_assertions_passed": True,
        "case_count": len(result),
        "maximum_fourth_moment_ratio": max(x["replica_fourth_over_nine_trace_squared"] for x in result),
        "maximum_reset_ratio": max(x["absolute_trace_increment_over_reset_budget"] for x in result),
        "report": str(destination),
    }))


if __name__ == "__main__":
    main()
