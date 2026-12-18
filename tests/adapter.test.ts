import test from "node:test";
import assert from "node:assert/strict";
import { assertProofReceipt, callQpuTool, callQpuToolExpectError, getQuantumlibEntry, listQpuTools, REPOSITORY, runModelProbe } from "../src/index.ts";

test(`${REPOSITORY} TypeScript adapter connects cleanly and tests all mapped tools`, async () => {
  const { tools } = await listQpuTools();
  assert.ok(tools.some((t) => t.name === "chemistry-simulation"));
  const meta = await getQuantumlibEntry();
  assert.equal(meta.structuredContent.repositories[0].sealed, true);
  assertProofReceipt(meta);

  const probe = await runModelProbe();
  assertProofReceipt(probe);
  assert.equal((probe.structuredContent.molecule as { bondLength: number }).bondLength, 0.7414);

  const jw = await callQpuTool("chemistry-simulation", { fermion: "1.0 [0^ 0]\n" });
  assertProofReceipt(jw);
  assert.ok((jw.structuredContent.terms as unknown[]).length >= 1);

  await callQpuToolExpectError("chemistry-simulation", { bond_length: -2 });
});
