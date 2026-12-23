import test from "node:test";
import assert from "node:assert/strict";
import { hydrogenSto3g, quantumlibMetadata, REPOSITORY } from "../src/index.ts";

test(`${REPOSITORY} TypeScript adapter computes locally through upstream OpenFermion-PySCF`, () => {
  assert.equal(quantumlibMetadata().package, "openfermionpyscf");
  const h2 = hydrogenSto3g(0.7414);
  assert.equal(h2.molecule.bondLength, 0.7414);
  assert.ok(Math.abs(h2.molecule.hartreeFock - -1.1167) < 1e-3);
  assert.ok(Math.abs(h2.molecule.fci - -1.1373) < 1e-3);
  assert.throws(() => hydrogenSto3g(-2), /positive/);
});
