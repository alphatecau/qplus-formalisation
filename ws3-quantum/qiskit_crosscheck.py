#!/usr/bin/env python3
"""Qiskit Aer cross-check for Qplus-Quantum-Walk-Results-v1.

Reproduces the NumPy reference walk (quantum_walk.py) with Qiskit Aer
statevector simulation. The 216-dimensional evolution unitary U is
embedded in a 256-dimensional (8-qubit) unitary by direct sum with the
identity on the 40 unused basis states; the initial state has zero
amplitude there and U preserves that subspace, so the embedding does not
affect the walk.

Checks: full statevector agreement and position-distribution agreement
after 10 and 100 steps (Fourier coin, symmetric initial coin state).

Run with the deliverable venv: ./venv/bin/python qiskit_crosscheck.py
"""

import json

import numpy as np
from qiskit import QuantumCircuit
from qiskit.circuit.library import UnitaryGate
from qiskit_aer import AerSimulator

import quantum_walk as qw

TOL = 1e-8


def aer_statevector(psi216, U216, steps):
    dim = 256
    U256 = np.eye(dim, dtype=complex)
    U256[:216, :216] = U216
    psi256 = np.zeros(dim, dtype=complex)
    psi256[:216] = psi216
    qc = QuantumCircuit(8)
    qc.initialize(psi256)
    gate = UnitaryGate(U256)
    for _ in range(steps):
        qc.append(gate, range(8))
    qc.save_statevector()
    sim = AerSimulator(method="statevector")
    result = sim.run(qc).result()
    return np.asarray(result.get_statevector())


def main():
    print("Qiskit Aer cross-check — Qplus-Quantum-Walk-Results-v1")
    print("=" * 64)
    coin = qw.fourier_coin()
    U = qw.build_U(coin)
    psi0 = qw.initial_state(qw.COIN_SYMMETRIC)
    perm = qw.build_shift_permutation()

    out = {"tolerance": TOL, "checks": {}}
    ok_all = True
    for steps in (10, 100):
        psi_np = psi0.copy()
        for _ in range(steps):
            psi_np = qw.apply_step(psi_np, coin, perm)
        sv = aer_statevector(psi0, U, steps)
        leak = float(np.linalg.norm(sv[216:]))
        state_diff = float(np.max(np.abs(sv[:216] - psi_np)))
        dist_aer = qw.position_distribution(sv[:216])
        dist_np = qw.position_distribution(psi_np)
        dist_diff = float(np.max(np.abs(dist_aer - dist_np)))
        ok = state_diff < TOL and dist_diff < TOL and leak < TOL
        ok_all &= ok
        out["checks"][f"steps_{steps}"] = {
            "max_statevector_difference": state_diff,
            "max_distribution_difference": dist_diff,
            "leakage_into_unused_subspace": leak,
            "pass": bool(ok)}
        print(f"steps={steps:3d}: max |statevector diff| = {state_diff:.3e}; "
              f"max |distribution diff| = {dist_diff:.3e}; "
              f"leakage = {leak:.3e}; pass = {ok}")

    out["overall_pass"] = bool(ok_all)
    with open("qiskit-crosscheck.json", "w") as f:
        json.dump(out, f, indent=2)
    print("\nWrote qiskit-crosscheck.json")
    assert ok_all, "Qiskit cross-check FAILED"
    print("Qiskit Aer cross-check: PASS")


if __name__ == "__main__":
    main()
