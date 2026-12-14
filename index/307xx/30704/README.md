# 30704: Centralize doctest exclusions and optional-dependency requirements

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30704](https://github.com/sympy/sympy/issues/30704) |
| **State** | open |
| **Labels** | `CI`, `Testing` |
| **Opened** | 2026-10-09 |
| **Updated** | 2026-10-11 |

## Body

## Problem

While working on #30701, we discovered that some documentation doctests were not being run in CI because the files had been moved without updating the corresponding test configurations.

Currently, doctest selection is controlled in several places:

- `bin/doctest` maintains a blacklist of files.
- `sympy/testing/runtests.py` maintains additional exclusions, some dependent on installed packages.
- `bin/test_optional_dependencies.py` maintains a separate list of files to test when optional dependencies are installed.
- GitHub Actions determines which dependencies are installed in each testing environment.

These independently maintained lists can become inconsistent. In particular, a path can become obsolete without producing an error. Since the test runner can simply match no files, CI may pass without running the intended tests.

The documentation build does not necessarily detect this, since these paths are referenced by Python test configuration rather than Sphinx documentation references.

## Proposal

Introduce a single declarative configuration file, perhaps `.ci/doctests.json`, that identifies documentation files needing special treatment.

The default would remain unchanged: documentation files not listed in the configuration run in the ordinary doctest suite.

A file could have either:

- `requires`: optional dependencies needed to run its doctests.
- `skip_reason`: an explanation of why it is temporarily excluded from testing.

For example:

```
{
  "files": [
    {
      "path": "doc/src/explanation/modules/physics/biomechanics/biomechanics.rst",
      "requires": ["numpy", "scipy", "matplotlib"]
    },
    {
      "path": "doc/src/tutorials/physics/biomechanics/biomechanical-model-example.rst",
      "requires": ["numpy", "scipy", "matplotlib"]
    },
    {
      "path": "doc/src/explanation/modules/physics/mechanics/autolev_parser.rst",
      "skip_reason": "Missing double_pendulum.al fixture"
    }
  ]
}
```
The configuration would provide a single authoritative record of why a file is excluded from ordinary doctests and where it should be tested instead.

## Shared configuration reader

A small helper module, perhaps `sympy/testing/doctest_config.py`, could expose functionality such as:

- `regular_doctest_blacklist()` — files excluded from the ordinary doctest suite.
- `optional_doctest_files()` — files to run in the optional-dependency environment.
- `validate_doctest_config()` — checks for invalid or obsolete configuration entries.

`bin/doctest` and `bin/test_optional_dependencies.py` would read this configuration directly.

I would prefer this approach over generating or updating the existing test runner files from a configuration table, since generated files introduce another synchronization problem.

## Validate all configured paths

Even without centralizing the configuration immediately, we could add a code-quality test that validates paths appearing in the existing exclusion and optional-dependency lists.

For each explicitly configured path, the test should verify that:

1. The path exists and refers to a file within the SymPy repository.
2. It uses a consistent repository-relative representation, independent of platform-specific separators.
3. It does not appear more than once in the configuration.
4. Its dependency requirements are recognized.
5. An exclusion has a reason explaining why the file is not run.

The test should also verify that each explicitly configured test file is actually collected by its designated test runner.

**The important distinction is between a test passing and no test being selected.** A configured target matching zero test files should result in a failure rather than silently succeeding.

These checks could run in the existing code-quality CI job, before the full doctest suite is executed.

## Incremental implementation

It might be reasonable to introduce this in stages:

1. **Validation first.** Add tests ensuring existing explicitly configured paths are valid, and correct any obsolete entries.
2. **Centralize documentation configuration.** Move the documentation-specific exclusions and dependency requirements into one file, and make both doctest entry points consume it.
3. **Extend as useful.** Consider migrating relevant source-code doctest exclusions and supporting more specific dependency groups.

The first stage would be small, inexpensive, and independently useful.

## Additional considerations

A useful distinction is that a file can be excluded because it requires optional dependencies, because it has an unresolved failure, or because it cannot run without an external resource. These are different situations and should not all be represented by an unexplained blacklist entry.

Ideally, every excluded doctest file should have a documented reason and, whenever possible, an alternative CI job that runs it.

The immediate motivation is #30701, but the broader goal is to prevent documentation or source-code changes from silently eliminating test coverage.

## Automatic dependency checks

In addition to validating configured paths, we could add a
code-quality test that examines `.rst` files for optional dependencies.

For example, `doctest.DocTestParser` could extract executable examples,
and `ast` could identify imports of optional packages such as NumPy,
SciPy, and Matplotlib.

The test could then check that:

- Files requiring optional dependencies are excluded from ordinary
  doctests and included in the appropriate optional-dependency tests.
- Files excluded from ordinary doctests have a documented reason.
- Configured test files actually exist and are collected by their
  designated runners.
- Dependencies used only by Sphinx directives such as `.. plot::`
  are distinguished from dependencies required by executable doctests.

Static inspection cannot reliably detect dependencies used indirectly
through SymPy functions, so this would supplement rather than replace
runtime testing.

Initially, the check could report discrepancies without failing CI,
allowing us to establish a baseline before enforcing these rules.
