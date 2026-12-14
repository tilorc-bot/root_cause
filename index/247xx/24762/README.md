# 24762: Migration towards `pyproject.toml` and PEP 621 compliance

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24762](https://github.com/sympy/sympy/issues/24762) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-02-22 |
| **Updated** | 2023-02-22 |

## Body

Starting with [PEP 621](https://peps.python.org/pep-0621/), the Python community selected `pyproject.toml` as the standard way to specify project metadata. This is beneficial as all packaging tools will be able to understand it.

Many other packages/tools that we use have also added support for using `pyproject.toml` for their configuration, e.g. [mypy](https://mypy.readthedocs.io/en/stable/config_file.html?highlight=pyproject.toml#using-a-pyproject-toml-file) and [pytest](https://docs.pytest.org/en/7.2.x/reference/customize.html#pyproject-toml).

PR #24729 introduced `pyproject.toml` to SymPy so we're now able to also use it for other configuration as well. Doing so would help SymPy move towards compliance with PEP 621 and would also enable us to remove a couple of files in the repository's top level directory. Other scientific Python projects have also started doing this, e.g. (SciPy)[https://github.com/scipy/scipy/pull/13929].

This issue is to keep track of what is possible to relocate into `pyproject.toml` and what has been relocated.
