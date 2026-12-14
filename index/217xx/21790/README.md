# 21790: CI/CD feature request: add .drone.yml for drone-cli on local computer and drone CI server.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21790](https://github.com/sympy/sympy/issues/21790) |
| **State** | open |
| **Labels** | `GitHub Actions` |
| **Opened** | 2021-07-27 |
| **Updated** | 2021-08-03 |

## Body

Different developer have different local environment, CI workflow maybe difficult on local environment through GitHub workflow.

Add `.drone.yml` may be a good option for `drone-cli`.

Plus, in the future, `sympy` CI part may move to Drone service for fast execution speed.

`Drone` is a complete open source software, both its server and cli-tool are written in Golang, and just a single executable file.

Very easy to use.
