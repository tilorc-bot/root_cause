# 18847: Inequality Evaluation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18847](https://github.com/sympy/sympy/issues/18847) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2020-03-13 |
| **Updated** | 2020-03-14 |

## Body

The above should be always `True`, but this inequality remains unevaluated.
From : #18797
```python
In [51]: x = Symbol('x', real=True)                                                                                                                                                                         

In [52]: abs(1 + sqrt(1 + x**2)) >= abs(1 - sqrt(1 + x**2))                                                                                                                                                 
Out[52]: 
   ________       │   ________    │
  ╱  2            │  ╱  2         │
╲╱  x  + 1  + 1 ≥ │╲╱  x  + 1  - 1│

```
