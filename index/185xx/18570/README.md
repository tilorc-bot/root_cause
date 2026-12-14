# 18570: lambdify using separate dictionaries for locals and globals in exec()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18570](https://github.com/sympy/sympy/issues/18570) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2020-02-04 |
| **Updated** | 2020-02-04 |

## Body

I'm opening an issue for this instead of a PR because I'm not 100% it's a real issue and I don't have time to test it. Right no the exec() calls in `lambdify` use separate locals and globals dictionaries. For example

https://github.com/sympy/sympy/blob/0425d3d3396e6ad1d051cac29d94612e091af0a0/sympy/utilities/lambdify.py#L142

https://github.com/sympy/sympy/blob/0425d3d3396e6ad1d051cac29d94612e091af0a0/sympy/utilities/lambdify.py#L785-L802

This can cause problems because this causes Python to treat the code like it is in a class body. For example

```py
>>> exec("""
... a = 1
... [a for i in range(10)]
... """, {}, {})
Traceback (most recent call last):
  File "<stdin>", line 4, in <module>
  File "<string>", line 3, in <module>
  File "<string>", line 3, in <listcomp>
NameError: name 'a' is not defined
```

```py
>>> d = {}
>>> exec("""
... a = 1
... [a for i in range(10)]
... """, d, d)
```

We should investigate this. 
