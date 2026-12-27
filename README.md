# OpenFermion-PySCF · QPU Adapter

OpenFermion plugin to interface with the electronic structure package PySCF.

- **Upstream model**: <https://github.com/quantumlib/OpenFermion-PySCF>
- **Primary language**: Python
- **QPU endpoint**: <https://qpu.uuidna.com/api/mcp>
- **QPU tools**: `chemistry-simulation`
- **QPU register address**: `f9532bf9-26c9-18c0-a195-c267abc867cd`

## Test

```bash
npm run test:native   # PYTHONPATH=src python3 -m unittest discover -s tests -v
npm test              # node --test tests/adapter.test.ts
```

## Licence

CC-BY-NC-ND-4.0, the licence of the qpu service ([LICENSE](LICENSE)).
