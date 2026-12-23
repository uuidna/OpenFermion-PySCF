"""H2 STO-3G electronic structure computed locally with the upstream openfermionpyscf package."""

from __future__ import annotations

import tempfile
from importlib.metadata import version
from typing import Any

REPOSITORY = "OpenFermion-PySCF"
UPSTREAM = "https://github.com/quantumlib/OpenFermion-PySCF"


def hydrogen_sto3g(bond_length: float = 0.7414) -> dict[str, Any]:
    """PySCF Hartree-Fock and FCI for H2/STO-3G, and the ground energy of its Jordan-Wigner qubit Hamiltonian."""
    from openfermion import MolecularData, get_fermion_operator, get_ground_state, get_sparse_operator, jordan_wigner
    from openfermionpyscf import run_pyscf

    if not bond_length > 0:
        raise ValueError(f"bond_length must be positive, got {bond_length}")
    with tempfile.TemporaryDirectory() as data_directory:
        molecule = MolecularData([("H", (0, 0, 0)), ("H", (0, 0, bond_length))], "sto-3g", 1, 0, data_directory=data_directory)
        molecule = run_pyscf(molecule, run_scf=True, run_fci=True)
        qubit_hamiltonian = jordan_wigner(get_fermion_operator(molecule.get_molecular_hamiltonian()))
    ground_energy, _ = get_ground_state(get_sparse_operator(qubit_hamiltonian, n_qubits=molecule.n_qubits))
    return {
        "repository": REPOSITORY,
        "molecule": {
            "geometry": molecule.geometry,
            "bondLength": bond_length,
            "basis": molecule.basis,
            "multiplicity": molecule.multiplicity,
            "charge": molecule.charge,
            "nuclearRepulsion": float(molecule.nuclear_repulsion),
            "hartreeFock": float(molecule.hf_energy),
            "fci": float(molecule.fci_energy),
        },
        "qubitHamiltonian": {"qubits": molecule.n_qubits, "terms": len(qubit_hamiltonian.terms), "groundEnergy": float(ground_energy)},
        "openfermionpyscf": version("openfermionpyscf"),
        "pyscf": version("pyscf"),
    }


def quantumlib_metadata() -> dict[str, Any]:
    return {
        "repository": REPOSITORY,
        "upstream": UPSTREAM,
        "package": "openfermionpyscf",
        "version": version("openfermionpyscf"),
        "functions": ["hydrogen_sto3g"],
    }
