import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

export const REPOSITORY = "OpenFermion-PySCF";

const SRC = fileURLToPath(new URL(".", import.meta.url));

export interface HydrogenResult {
  repository: string;
  molecule: {
    geometry: Array<[string, [number, number, number]]>;
    bondLength: number;
    basis: string;
    multiplicity: number;
    charge: number;
    nuclearRepulsion: number;
    hartreeFock: number;
    fci: number;
  };
  qubitHamiltonian: { qubits: number; terms: number; groundEnergy: number };
  openfermionpyscf: string;
  pyscf: string;
}

export interface QuantumlibMetadata {
  repository: string;
  upstream: string;
  package: string;
  version: string;
  functions: string[];
}

function runPython<T>(args: string[]): T {
  const python = process.env.PYTHON ?? "python3";
  const run = spawnSync(python, ["-m", "openfermion_pyscf_qpu", ...args], {
    encoding: "utf8",
    env: { ...process.env, PYTHONPATH: [SRC, process.env.PYTHONPATH].filter(Boolean).join(":") },
  });
  if (run.error) throw run.error;
  const out = JSON.parse(run.stdout || "{}");
  if (run.status !== 0) throw new Error(out.error ?? run.stderr);
  return out as T;
}

export function quantumlibMetadata(): QuantumlibMetadata {
  return runPython<QuantumlibMetadata>(["metadata"]);
}

export function hydrogenSto3g(bondLength = 0.7414): HydrogenResult {
  return runPython<HydrogenResult>(["hydrogen_sto3g", String(bondLength)]);
}
