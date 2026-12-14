# 30000: parse_latex with the default ANTLR backend raises RecursionError on nested parenthesis groups

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30000](https://github.com/sympy/sympy/issues/30000) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-07-01 |
| **Updated** | 2026-07-01 |

## Body

### Description

`sympy.parsing.latex.parse_latex()` defaults to the ANTLR backend when that optional parser dependency is available. A compact LaTeX input made from nested parenthesis groups can raise a raw `RecursionError` instead of returning a parsed expression or a controlled parser/library error.

This was found during automated parser edge-case exploration. I am reporting it as a parser robustness bug because callers that accept LaTeX input may see an uncaught Python recursion exception for a short, syntactically simple expression.

### Code path

On current `master` (`1a2501b30c1b2e7b97818895b62c61ae5b15ea52`), the relevant path still appears to be:

- [`parse_latex(..., backend="antlr")`](https://github.com/sympy/sympy/blob/1a2501b30c1b2e7b97818895b62c61ae5b15ea52/sympy/parsing/latex/__init__.py#L161-L213) dispatches to the ANTLR parser by default.
- [`_parse_latex_antlr.parse_latex()`](https://github.com/sympy/sympy/blob/1a2501b30c1b2e7b97818895b62c61ae5b15ea52/sympy/parsing/latex/_parse_latex_antlr.py#L61-L85) builds the lexer/parser and calls `parser.math().relation()`.
- The grammar's [`group`](https://github.com/sympy/sympy/blob/1a2501b30c1b2e7b97818895b62c61ae5b15ea52/sympy/parsing/latex/LaTeX.g4#L223-L227) rule recurses through `expr`.
- The generated parser's parenthesis branch calls [`self.expr()`](https://github.com/sympy/sympy/blob/1a2501b30c1b2e7b97818895b62c61ae5b15ea52/sympy/parsing/latex/_antlr/latexparser.py#L1818-L1831) for each nested group.

### Reproduction

The base SymPy install only requires `mpmath`; this reproduction installs `antlr4-python3-runtime==4.11` because the default ANTLR LaTeX backend requires it.

`Dockerfile`:

```Dockerfile
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN python -m pip install --no-cache-dir mpmath antlr4-python3-runtime==4.11 lark

COPY repro.py /opt/repro/repro.py

WORKDIR /opt/repro
ENTRYPOINT ["python", "/opt/repro/repro.py"]
```

`run.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail

IMAGE_TAG="sympy-parse-latex-recursion-repro"
REPO_URL="${REPO_URL:-https://github.com/sympy/sympy.git}"
PINNED_COMMIT="e2bfd560488dceb1cb0be072f57f29b0b756f085"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
WORKDIR="$(mktemp -d "${SCRIPT_DIR}/.sympy-repro-work.XXXXXX")"

cleanup() {
  rm -rf "${WORKDIR}"
}
trap cleanup EXIT

CHECKOUT_DIR="${WORKDIR}/repo"

git clone --quiet --filter=blob:none "${REPO_URL}" "${CHECKOUT_DIR}"
git -C "${CHECKOUT_DIR}" checkout --quiet "${PINNED_COMMIT}"

docker build --quiet -t "${IMAGE_TAG}" "${SCRIPT_DIR}" >/dev/null
docker run --rm --network none -v "${CHECKOUT_DIR}:/target-repo:ro" "${IMAGE_TAG}"
```

`repro.py`:

```python
from __future__ import annotations

import sys
from pathlib import Path


TARGET_REPO = Path("/target-repo")


def main() -> int:
    if not TARGET_REPO.is_dir():
        print("ERROR: /target-repo mount is missing", file=sys.stderr)
        return 2

    sys.path.insert(0, str(TARGET_REPO))

    from sympy.parsing.latex import parse_latex

    control_input = "(" * 60 + "x" + ")" * 60
    nested_input = "(" * 70 + "x" + ")" * 70

    parse_latex(control_input)
    print("CONTROL_PARSE_OK depth=60")

    try:
        parse_latex(nested_input)
    except RecursionError as exc:
        print("NESTED_EXCEPTION=%s" % type(exc).__name__)
        print("NESTED_MESSAGE=%s" % str(exc).splitlines()[0])
        print("SYMPY_LATEX_RECURSION_REPRODUCED")
        return 0

    print("ERROR: nested input parsed without RecursionError", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
```

### Observed behavior

In the original Docker run for the same `parse_latex` call sequence, the 60-level control input parsed successfully, and the 70-level nested input raised:

```text
RecursionError
maximum recursion depth exceeded
```

### Expected behavior

`parse_latex()` should either parse the input or fail with a controlled SymPy/parser exception or diagnostic for excessive nesting, rather than surfacing a raw Python `RecursionError`.

### Version notes

- Reproduced with SymPy checked out at `e2bfd560488dceb1cb0be072f57f29b0b756f085`.
- A static check against current `master` at `1a2501b30c1b2e7b97818895b62c61ae5b15ea52` shows the same default ANTLR dispatch and nested group parser path.
