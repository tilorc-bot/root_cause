# 27116: Use hatchling as a build backend

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27116](https://github.com/sympy/sympy/issues/27116) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-09-28 |
| **Updated** | 2025-06-17 |

## Body

Although SymPy now has a pyproject.toml it is missing the `project` table. See:

https://packaging.python.org/en/latest/tutorials/packaging-projects/

This means that various packaging frontend tools will use setuptools as the build backend as specified in PEP 517:

https://peps.python.org/pep-0517/

> If the pyproject.toml file is absent, or the build-backend key is missing, the source tree is not using this specification, and tools should revert to the legacy behaviour of running setup.py (either directly, or by implicitly invoking the `setuptools.build_meta:__legacy__` backend).

The first thing that should be done now for SymPy is at least to add the project section in pyproject.toml specifying setuptools as the build backend and then remove setup.py altogether. This is now the modern expected way to use setuptools for building a Python project:

https://setuptools.pypa.io/en/latest/userguide/quickstart.html

Actually though I think that it would be better to migrate to a different build backend rather than setuptools. There are a number of alternatives here but I think that for SymPy the best option is hatchling. Configuring the use of hatchling is described here:

https://hatch.pypa.io/latest/config/build/

Note that hatchling is associated with the hatch project frontend tool but the point of PEP 517 is that you should be able to freely mix and match frontends and backends. In other words you can use whatever pip, uv, hatch, conda etc frontends regardless of what the build backend is. Currently the SymPy codebase is not fully compatible with e.g. using uv as a frontend tool (for anything more than just installation) because it lacks the project section in pyproject.toml though.

There are alternatives to hatchling as a build backend such as flit, poetry-core, pdm-backend, meson-python, scikit-build etc and obviously setuptools. This is my summary of the differences:

- setuptools. It is still fine to use setuptools but other backends have made improvements over setuptools while setuptools itself cannot really improve easily because of backwards compatibility constraints. Use of setuptools is widespread but I would not recommend it for new projects or as a desirable option among these.

- flit. The flit backend is deliberately minimal and basic. I believe it lacks some basic features like editable installs that we would want for SymPy.

- poetry-core is I think quite tied to poetry itself which I would not recommend for SymPy. I think poetry makes more sense for projects that are applications rather than libraries and that want to do things like pinning all dependencies etc.

- pdm-backend is again tied to the pdm project frontend much like poetry. Probably pdm would be a better choice for frontend but it is not so widely used and I expect that it will not last in the future of Python packaging.

- meson-python and scikit-build are for building more complex projects with non-Python modules and dependencies. For example python-flint now uses meson-python which brings a massive improvement in build configuration and development UX. These are much more complicated though then the other backends that are mainly designed for Python-only projects.

- hatchling. This is the default recommendation in the Python packaging user guide. Besides setuptools, hatchling is the only build backend that is maintained under the PyPA (Python packaging authority) umbrella. It is also the default recommended by uv when creating new Python projects. I have tested it out elsewhere and found that it works well.

One reason that I would like to use hatchling as backend is so that I can use the `hatch version` command to bump versions and manage the version packaging metadata and to single source the version. Note though that using hatchling as a build backend does not imply that anyone needs to use hatch as a frontend either to install sympy or to do development work.

We could separately consider whether or not to make use of hatch as a development frontend. In that role it can do the equivalent of what tools like nox can do e.g. to manage virtual environments for running tests, building docs etc. This would mean that you could do e.g.
```
hatch run docs:build
```
which would either reuse create a virtual environment if needed, install all of the dependencies needed for building the docs and then build the docs. This issue is not about using hatch as a development frontend though and is just about adding the project section in pyproject.toml and using hatchling instead of setuptools as the build backend.

I have some experience with using each of these backends (except pdm-backend) and have concluded that hatchling is the better choice for sympy.

Adding the project table and using hatchling as a build backend basically amounts to adding this in pyproject.toml (a bit more is needed to define exactly which files to include/exclude):
```toml
[project]
name = "sympy"
version = "1.14.0"
authors = [
  # ...
]
description = "Computer algebra system"
readme = "README.md"
requires-python = ">=3.8"
classifiers = [
    "Programming Language :: Python :: 3",
    "License :: OSI Approved :: MIT License",
    "Operating System :: OS Independent",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build]

# Files included in sdist:
include = [
    "sympy",
    "LICENSE",
    "AUTHORS",
    # ...
]

[tool.hatch.build.targets.wheel]

# Files included in wheel:
packages = [
    "sympy",
]
```
Then any installer that can install from sdist or VCS checkout should be able to install using this metadata. Likewise any PEP 517 frontend can be used to build sdist and wheel.

I think that most SymPy contributors would not notice the build backend. If you install using e.g. `pip install [--editable] .` for development then the hatchling requirement gets installed into a temporary venv behind the scenes (just as setuptools does now). If you run these same commands without build isolation then you would need to e.g. `pip install hatchling` first. This is also true of setuptools for newer Python versions though: it is not included by default any more just as distutils has been removed altogether.

We can delete the setup.py altogether once we have these sections in pyproject.toml. An alternative would be to continue to use setuptools as build backend but migrate everything from setup.py to pyproject.toml to use the modern way to configure setuptools. I don't see any advantage in continuing to use setuptools any more though and migrating from setup.py to pyproject.toml is just as much work either way.
