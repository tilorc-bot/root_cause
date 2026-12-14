# 26047: compositerange (like primerange) and coprimes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26047](https://github.com/sympy/sympy/issues/26047) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2024-01-05 |
| **Updated** | 2024-12-30 |

## Body

Efficiently generating the composite numbers in a given range is something that might be implemented as [here](https://stackoverflow.com/a/77758948/1089161).

I am not sure if generating lists of coprime numbers in a given range is also of interest:
```python
def coprimes(a,b=None,*,recursive=False):
    """yield lists of numbers in range(a,b) which are all coprime (i.e. gcd is 1).
    All possible subsets can be found by setting recursive=True.
    """
    # see also https://math.stackexchange.com/a/3481401/122921
    if b is None: a, b = 1, a
    for i in range(a, b-1):
        rv = [i]
        if i%2==0:
            j = i+1
        else:
            rv.append(i+1)
            j = i+2
        for j in range(j,b,2):
                if all(igcd(j,k)==1 for k in rv):
                    rv.append(j)
        if recursive:
            for s in subsets(rv):
                if len(s) > 1: yield s
        else:
            yield rv
```
e.g.
```python
>>> for i in coprimes(20):print(i)
...
[1, 2, 3, 5, 7, 11, 13, 17, 19]
[2, 3, 5, 7, 11, 13, 17, 19]
[3, 4, 5, 7, 11, 13, 17, 19]
[4, 5, 7, 9, 11, 13, 17, 19]
[5, 6, 7, 11, 13, 17, 19]
[6, 7, 11, 13, 17, 19]
[7, 8, 9, 11, 13, 17, 19]
[8, 9, 11, 13, 17, 19]
[9, 10, 11, 13, 17, 19]
[10, 11, 13, 17, 19]
[11, 12, 13, 17, 19]
[12, 13, 17, 19]
[13, 14, 15, 17, 19]
[14, 15, 17, 19]
[15, 16, 17, 19]
[16, 17, 19]
[17, 18, 19]
[18, 19]
```
