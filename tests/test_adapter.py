import unittest
from openfermion_pyscf_qpu import hydrogen_sto3g, quantumlib_metadata


class OpenFermionPyscfAdapterTests(unittest.TestCase):
    def test_pyscf_hydrogen(self) -> None:
        repo = quantumlib_metadata()["structuredContent"]["repositories"][0]
        self.assertEqual(repo["name"], "OpenFermion-PySCF")
        self.assertTrue(repo["sealed"])
        chem = hydrogen_sto3g(0.7414)["structuredContent"]
        self.assertAlmostEqual(chem["molecule"]["bondLength"], 0.7414, places=4)
        self.assertLess(chem["molecule"]["hartreeFock"], -1.0)


if __name__ == "__main__":
    unittest.main()
