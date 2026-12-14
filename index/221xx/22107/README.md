# 22107: Missing requirements when installing sympy with pip

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22107](https://github.com/sympy/sympy/issues/22107) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2021-09-17 |
| **Updated** | 2021-09-21 |

## Body

I created a new environment and launched the following command:

```
pip install --no-cache-dir sympy
```

This is the output:

```
Collecting sympy
  Downloading sympy-1.8-py3-none-any.whl (6.1 MB)
     |████████████████████████████████| 6.1 MB 518 kB/s 
Collecting mpmath>=0.19
  Downloading mpmath-1.2.1-py3-none-any.whl (532 kB)
     |████████████████████████████████| 532 kB 600 kB/s 
Installing collected packages: mpmath, sympy
Successfully installed mpmath-1.2.1 sympy-1.8
```

Why numpy, scipy, matplotlib, ... were not installed?
