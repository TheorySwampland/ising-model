"""Finite actual-average diagnostics only; not a mathematical proof.

Author: /root/advance_actual_average, 2026-10-12.
Uses the original complete two-current component law reconstructed by a
finite connected-component recursion, original q=w/max(Gw), original
current-component Gram energy, and one common actual Gaussian output.
No source-column Gram replacement, component-law resampling, or
normalizer deletion is made. Frozen AC and MC files are untouched.
Run only through uv run.
"""

from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import numpy as np


class FiniteModel:
    def __init__(self, couplings, source):
        self.J = np.asarray(couplings, dtype=float)
        self.w = np.asarray(source, dtype=float)
        self.n = len(self.w)
        assert self.J.shape == (self.n, self.n)
        assert np.allclose(self.J, self.J.T)
        assert np.allclose(np.diag(self.J), 0)
        assert np.min(self.J) >= 0 and np.min(self.w) > 0
        self.full = (1 << self.n) - 1
        self.masks = list(range(1 << self.n))
        self.sigma = {}
        self.prior = {}
        self.Z = np.zeros(1 << self.n)
        self.G = {}
        for mask in self.masks:
            inds = [i for i in range(self.n) if mask & (1 << i)]
            spins = np.zeros((1 << len(inds), self.n))
            if inds:
                spins[:, inds] = list(itertools.product((-1.0, 1.0), repeat=len(inds)))
            energies = np.einsum("si,ij,sj->s", spins, self.J, spins) / 2
            e = np.exp(energies)
            self.Z[mask] = np.mean(e)
            prob = e / np.sum(e)
            self.sigma[mask] = spins
            self.prior[mask] = prob
            self.G[mask] = np.einsum("s,si,sj->ij", prob, spins, spins)
        self.F = self.G[self.full] @ self.w
        self.q = self.w / np.max(self.F)
        self.sqrtq = np.sqrt(self.q)
        self.f = self.sqrtq * self.F
        self.A = self.sqrtq[:, None] * self.G[self.full] * self.sqrtq[None, :]
        self.rho = float(np.linalg.eigvalsh(self.A)[-1])
        assert np.max(self.q * self.F - self.w) < 1e-12
        assert self.rho <= 1 + 1e-12

        # W[mask,x,k] is the complete-union internal two-current weight.
        # Z_mask^2 G_mask[x,k] decomposes over the component D containing
        # both marked endpoints, with the exterior factor Z_(mask-D)^2.
        self.W = np.zeros((1 << self.n, self.n, self.n))
        for mask in sorted(self.masks, key=int.bit_count):
            if mask == 0:
                continue
            internal = self.Z[mask] ** 2 * self.G[mask]
            sub = (mask - 1) & mask
            while sub:
                internal = internal - self.W[sub] * self.Z[mask ^ sub] ** 2
                sub = (sub - 1) & mask
            scale = self.Z[mask] ** 2
            assert np.min(internal) >= -1e-10 * scale
            # Floating-point zeroing is diagnostic stabilization, not a proof.
            self.W[mask] = np.maximum(internal, 0)
        self.Q = np.zeros((self.n, 1 << self.n))
        for mask in self.masks:
            self.Q[:, mask] = (
                (self.w @ self.W[mask])
                * (self.Z[self.full ^ mask] / self.Z[self.full]) ** 2
                / self.F
            )
        self.q_law_error = float(np.max(np.abs(self.Q.sum(axis=1) - 1)))
        assert self.q_law_error < 1e-9
        self.B = np.stack([
            self.A - self.sqrtq[:, None] * self.G[self.full ^ mask] * self.sqrtq[None, :]
            for mask in self.masks
        ])
        assert np.min(self.B) > -1e-12
        self.M = np.array([
            sum(self.q[i] for i in range(self.n) if mask & (1 << i))
            for mask in self.masks
        ])
        self.marks = self.Q.T[:, :, None, None] * self.B[:, None, :, :]
        self.U0 = np.einsum("kc,cij->kij", self.Q, self.B)
        self.root_weight = 4 * self.f ** 2
        self.T0 = float(np.einsum("k,kij,kij->", self.root_weight, self.U0, self.U0))
        assert self.T0 > 0
        s = self.sigma[self.full] * self.sqrtq
        x = self.sigma[self.full] @ self.w
        moment = np.einsum("a,a,ak,ai,aj->kij", self.prior[self.full], x, s, s, s)
        direct = (
            moment
            - self.f[:, None, None] * self.A[None, :, :]
            - self.f[None, :, None] * self.A[:, None, :]
            - self.f[None, None, :] * self.A[:, :, None]
        )
        self.tensor_identity_error = float(np.max(np.abs(direct + 2 * self.f[:, None, None] * self.U0)))
        assert self.tensor_identity_error < 1e-8 * max(1, float(np.max(np.abs(direct))))

    def output_arrays(self, z):
        """Each row of z is a single common full actual output coordinate."""
        batch = len(z)
        zetas = np.empty((batch, 1 << self.n))
        means = np.empty((batch, 1 << self.n, self.n))
        for mask in self.masks:
            s = self.sigma[mask] * self.sqrtq
            e = np.exp(z @ s.T) * self.prior[mask][None, :]
            zetas[:, mask] = e.sum(axis=1)
            means[:, mask, :] = e @ s / zetas[:, mask, None]
        fullzeta = zetas[:, self.full]
        rr = (zetas[:, [self.full ^ mask for mask in self.masks]] / fullzeta[:, None]) ** 2
        d = means[:, self.full, None, :] - means[:, [self.full ^ mask for mask in self.masks], :]
        U = np.einsum("ac,ckij->akij", rr, self.marks, optimize=True)
        score2 = np.einsum("acl,acl->ac", d, d)
        G = np.einsum("ac,ckij->akij", rr * (self.M[None, :] - score2), self.marks, optimize=True)
        grad = -2 * np.einsum("acl,ckij->akijl", rr[:, :, None] * d, self.marks, optimize=True)
        swapped = np.swapaxes(grad, -1, -2)
        norm_u = np.einsum("k,akij,akij->a", self.root_weight, U, U) / self.T0
        mass = 2 * np.einsum("k,akij,akij->a", self.root_weight, U, G) / self.T0
        full_grad = np.einsum("k,akijl,akijl->a", self.root_weight, grad, grad) / self.T0
        four_j = np.einsum("k,akijl,akijl->a", self.root_weight, grad, swapped) / self.T0
        curl = 0.5 * np.einsum("k,akijl,akijl->a", self.root_weight, grad - swapped, grad - swapped) / self.T0
        assert np.max(np.abs(full_grad - curl - four_j)) < 1e-9 * max(1, float(np.max(full_grad)))
        return fullzeta, np.stack([norm_u, mass, full_grad, curl, four_j], axis=1)

    def quadrature(self, t, order=16, chunk_size=2048):
        """Product Gauss-Hermite integration of the exact actual density."""
        nodes, weights = np.polynomial.hermite.hermgauss(order)
        nodes = np.sqrt(2 * t) * nodes
        weights = weights / np.sqrt(np.pi)
        result = np.zeros(6)
        prefactor = math.exp(-t * float(self.q.sum()) / 2)
        index_iter = itertools.product(range(order), repeat=self.n)
        while True:
            chunk = list(itertools.islice(index_iter, chunk_size))
            if not chunk:
                break
            inds = np.asarray(chunk)
            z = nodes[inds]
            gauss_weight = np.prod(weights[inds], axis=1)
            fullzeta, values = self.output_arrays(z)
            actual_weight = gauss_weight * prefactor * fullzeta
            result[0] += np.sum(actual_weight)
            result[1:] += actual_weight @ values
        normalization, likelihood, mass, full_grad, curl, four_j = result
        return {
            "t": float(t),
            "order": order,
            "quadrature_points": order ** self.n,
            "rho": self.rho,
            "actual_density_integral": float(normalization),
            "L": float(likelihood),
            "mass_payment": float(mass),
            "full_gradient": float(full_grad),
            "half_curl_square": float(curl),
            "four_J": float(four_j),
            "R_curl": float(curl - mass),
            "L_prime": float(full_grad - mass),
            "curl_over_mass": float(curl / mass) if mass > 0 else None,
            "MC8_contraction_cap": float(4 * t * self.rho ** 2 / (1 - 4 * t * self.rho) * likelihood) if 4 * t * self.rho < 1 else None,
            "diagnostic_only": True,
        }

    def identity(self):
        return {
            "couplings": self.J.tolist(),
            "source": self.w.tolist(),
            "rates": self.q.tolist(),
            "rho": self.rho,
            "T0": self.T0,
            "Q_probability_error": self.q_law_error,
            "initial_tensor_identity_error": self.tensor_identity_error,
        }


def graph(n, edges, coupling):
    J = np.zeros((n, n))
    for i, j in edges:
        J[i, j] = J[j, i] = coupling
    return J


def initial_cases():
    triangle = [(0, 1), (1, 2), (2, 0)]
    square = [(0, 1), (1, 2), (2, 3), (3, 0)]
    complete4 = list(itertools.combinations(range(4), 2))
    cases = [("independent3", np.zeros((3, 3)), [1, 0.5, 0.2])]
    for coupling in (0.1, 0.4, 1.0, 2.0):
        for source in ([1, 1, 1], [1, 0.2, 0.01]):
            cases.append((f"triangle_J{coupling}_w{source}", graph(3, triangle, coupling), source))
    for edges, label in ((square, "square"), (complete4, "K4")):
        for coupling in (0.2, 0.7, 1.5):
            for source in ([1, 1, 1, 1], [1, 0.3, 0.03, 0.002]):
                cases.append((f"{label}_J{coupling}_w{source}", graph(4, edges, coupling), source))
    return cases


if __name__ == "__main__":
    out = []
    for label, J, source in initial_cases():
        model = FiniteModel(J, source)
        records = [model.quadrature(t, order=20 if model.n == 3 else 14) for t in (0.05, 0.15, 0.24)]
        entry = {"label": label, "model": model.identity(), "records": records}
        out.append(entry)
        print(json.dumps({
            "label": label,
            "max_R_curl": max(r["R_curl"] for r in records),
            "max_curl_over_mass": max(r["curl_over_mass"] for r in records),
            "min_L": min(r["L"] for r in records),
        }), flush=True)
    Path("mass-curl-cycle-diagnostics.json").write_text(
        json.dumps({
            "status": "Exploratory floating-point product-quadrature diagnostics only; no theorem or certified sign.",
            "author": "/root/advance_actual_average",
            "date": "2026-10-12",
            "cases": out,
        }, indent=2) + "\n"
    )

