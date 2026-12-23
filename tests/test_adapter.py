import unittest

from openfermion_pyscf_qpu import hydrogen_sto3g, quantumlib_metadata


class OpenFermionPyscfAdapterTests(unittest.TestCase):
    def test_metadata_names_upstream_package(self) -> None:
        meta = quantumlib_metadata()
        self.assertEqual(meta["repository"], "OpenFermion-PySCF")
        self.assertEqual(meta["package"], "openfermionpyscf")

    def test_hydrogen_sto3g_energies(self) -> None:
        chem = hydrogen_sto3g(0.7414)
        mol = chem["molecule"]
        self.assertAlmostEqual(mol["bondLength"], 0.7414, places=4)
        self.assertEqual(mol["basis"], "sto-3g")
        self.assertAlmostEqual(mol["hartreeFock"], -1.1167, places=3)
        self.assertAlmostEqual(mol["fci"], -1.1373, places=3)
        self.assertEqual(chem["qubitHamiltonian"]["qubits"], 4)
        self.assertAlmostEqual(chem["qubitHamiltonian"]["groundEnergy"], mol["fci"], places=8)

    def test_dissociation_raises_energy(self) -> None:
        self.assertGreater(hydrogen_sto3g(1.5)["molecule"]["fci"], hydrogen_sto3g(0.7414)["molecule"]["fci"])

    def test_rejects_bad_input(self) -> None:
        with self.assertRaises(ValueError):
            hydrogen_sto3g(-2.0)

    def test_no_network_client_remains(self) -> None:
        import importlib.util

        self.assertIsNone(importlib.util.find_spec("openfermion_pyscf_qpu.mcp_client"))


if __name__ == "__main__":
    unittest.main()
