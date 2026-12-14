# 20210: Solve missing solutions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20210](https://github.com/sympy/sympy/issues/20210) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2020-10-05 |
| **Updated** | 2022-02-23 |

## Body

Running the following code using sympy v1.6.2

```python
x,y,z,l = symbols('x y z L', real=True)
f = x * x * y * y * z * z

g = x * x + y * y + z * z - 1

print(f)
print(g)

dfx = diff(f, x)
dfy = diff(f, y)
dfz = diff(f, z)

dgx = diff(g, x)
dgy = diff(g, y)
dgz = diff(g, z)

eq1 = Eq(dfx, l * dgx)
eq2 = Eq(dfy, l * dgy)
eq3 = Eq(dfz, l * dgz)
eq4 = Eq(g, 0)

result = solve([eq1, eq2, eq3, eq4],(x,y,z,l), dict=True)
print(result)
```

Gives the following solutions

```
{x: 0, y: -sqrt(1 - z**2), L: 0}
{x: 0, y: sqrt(1 - z**2), L: 0}
{x: -sqrt(1 - y**2), L: 0, z: 0}
{x: -sqrt(1 - z**2), L: 0, y: 0}
{x: 0, L: 0, y: 0, z: -1}
{x: 0, L: 0, y: 0, z: -1}
{x: 0, y: 0, z: -1, L: 0}
{x: 0, y: 0, z: -1, L: 0}
{x: 0, L: 0, y: 0, z: 1}
{x: 0, L: 0, y: 0, z: 1}
{x: 0, y: 0, z: 1, L: 0}
{x: 0, y: 0, z: 1, L: 0}
{x: -sqrt(2)/2, L: 0, y: -sqrt(2)/2, z: 0}
{x: -sqrt(2)/2, L: 0, y: sqrt(2)/2, z: 0}
{x: -sqrt(3)/3, L: 1/9, y: -sqrt(3)/3, z: -sqrt(3)/3}
{x: -sqrt(3)/3, L: 1/9, y: -sqrt(3)/3, z: sqrt(3)/3}
{x: -sqrt(3)/3, L: 1/9, y: sqrt(3)/3, z: -sqrt(3)/3}
{x: -sqrt(3)/3, L: 1/9, y: sqrt(3)/3, z: sqrt(3)/3}
```

Yet if we add add the extra condition that `x == sqrt(3) / 3` we receive the following additional results

```
{x: sqrt(3)/3, y: -sqrt(3)/3, z: -sqrt(3)/3, L: 1/9}
{x: sqrt(3)/3, y: -sqrt(3)/3, z: sqrt(3)/3, L: 1/9}
{x: sqrt(3)/3, y: sqrt(3)/3, z: -sqrt(3)/3, L: 1/9}
{x: sqrt(3)/3, y: sqrt(3)/3, z: sqrt(3)/3, L: 1/9}
```
