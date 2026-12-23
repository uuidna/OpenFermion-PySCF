"""JSON command line: python -m openfermion_pyscf_qpu metadata | hydrogen_sto3g <bond_length>."""

from __future__ import annotations

import json
import sys

from .adapter import hydrogen_sto3g, quantumlib_metadata

COMMANDS = {
    "metadata": (quantumlib_metadata, ()),
    "hydrogen_sto3g": (hydrogen_sto3g, (float,)),
}


def main(argv: list[str]) -> int:
    command = COMMANDS.get(argv[0]) if argv else None
    if command is None or len(argv) - 1 != len(command[1]):
        print(json.dumps({"error": "usage: " + " | ".join(COMMANDS)}))
        return 2
    function, parsers = command
    try:
        result = function(*(parse(arg) for parse, arg in zip(parsers, argv[1:])))
    except ValueError as error:
        print(json.dumps({"error": str(error)}))
        return 2
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
