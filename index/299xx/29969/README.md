# 29969: `substitution()` returns a non-empty solution for inconsistent systems

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29969](https://github.com/sympy/sympy/issues/29969) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-06-27 |
| **Updated** | 2026-06-27 |

## Body

## Description

`substitution()` does not correctly detect contradictory equations in a system. Instead of returning `EmptySet` for an inconsistent system, it returns a non-empty solution by effectively keeping one of the conflicting assignments.

This produces mathematically incorrect results for systems that have no valid solution.

## Minimal Reproducer

```python
from sympy import symbols, EmptySet
from sympy.solvers.solveset import substitution

a = symbols("a")

result = substitution(
    [
        a - 1,
        a - 2,
    ],
    [a]
)

print(result)
```

## Expected Result

```python
EmptySet
```

The system simultaneously requires

```text
a = 1
a = 2
```

which is inconsistent and therefore has no solution.

## Actual Result

```python
{(2,)}
```

---

## Additional Example

```python
from sympy import symbols
from sympy.solvers.solveset import substitution

h, k, f = symbols("h k f")

result = substitution(
    [
        h - 1,
        k - 1,
        f - 2,
        f - 4,
        -2*k,
    ],
    [h, k, f]
)

print(result)
```

### Expected

```python
EmptySet
```

### Actual

```python
{(1, 1, f)}
```

In this example, the system requires both

```text
f = 2
f = 4
```

and

```text
k = 1
k = 0
```

so the system is inconsistent and should not return a non-empty solution.

---

## Reproducible Test Cases

```python
from sympy import symbols, EmptySet
from sympy.solvers.solveset import substitution

a, b, h, k, f = symbols("a b h k f")

tests = [
    (
        "Simple contradiction",
        [a - 1, a - 2],
        [a],
        EmptySet,
    ),
    (
        "Contradictory assignments",
        [
            h - 1,
            k - 1,
            f - 2,
            f - 4,
            -2*k,
        ],
        [h, k, f],
        EmptySet,
    ),
    (
        "Hidden contradiction",
        [
            a - 1,
            2*a - 3,
        ],
        [a],
        EmptySet,
    ),
    (
        "Indirect contradiction",
        [
            a - b,
            b - 2,
            a - 3,
        ],
        [a, b],
        EmptySet,
    ),
]

for name, equations, variables, expected in tests:
    result = substitution(equations, variables)
    print(f"{name}")
    print(f"Expected: {expected}")
    print(f"Actual:   {result}")
    print()
```

Current output:

```text
Simple contradiction
Expected: EmptySet
Actual:   {(2,)}

Contradictory assignments
Expected: EmptySet
Actual:   {(1, 1, f)}

Hidden contradiction
Expected: EmptySet
Actual:   {(1,)}

Indirect contradiction
Expected: EmptySet
Actual:   EmptySet
```

The first three cases return non-empty solution sets despite the systems being inconsistent.

---

## Expected Behavior

If the system of equations is inconsistent, `substitution()` should return

```python
EmptySet
```

rather than returning a partial or parametric solution.

