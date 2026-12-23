# OpenFermion-PySCF · QPU Adapter

OpenFermion plugin to interface with the electronic structure package PySCF.

- **Upstream model**: <https://github.com/quantumlib/OpenFermion-PySCF>
- **Primary language**: Python
- **Computed by**: the upstream `openfermionpyscf` package with PySCF, locally (`hydrogen_sto3g`: H2 STO-3G Hartree–Fock and FCI, plus exact diagonalisation of the Jordan–Wigner qubit Hamiltonian); no network call

## Test

```bash
npm run test:native   # PYTHONPATH=src ${PYTHON:-python3} -m unittest discover -s tests -v (Python ≥ 3.10 with openfermionpyscf installed)
npm test              # node --test tests/adapter.test.ts
```
