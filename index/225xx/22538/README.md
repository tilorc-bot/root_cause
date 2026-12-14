# 22538: Multiple For loops in a CodeBlock?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22538](https://github.com/sympy/sympy/issues/22538) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2021-11-21 |
| **Updated** | 2021-12-02 |

## Body

Hi,

I'm wondering if there is any workaround to generate code for the following program:
```python
from sympy import Range, ccode, symbols, IndexedBase
from sympy.codegen.ast import CodeBlock, For, Assignment

c0, c1 = symbols("c0 c1", integer=True)
A = IndexedBase("A", shape=1)
B = IndexedBase("B", shape=1)
code = CodeBlock(
    For(c0, iterable=Range(10), body=CodeBlock(Assignment(A[c0], 0))),
    For(c1, iterable=Range(20), body=CodeBlock(Assignment(B[c1], 0))),
)

print(ccode(code))
```

Currently, this throws a cryptic error:
```python
AttributeError: 'Symbol' object has no attribute 'label'
```
I'm guessing that this due to the following hint in the documentation:
> For now only assignments are supported. This restriction will be lifted in the future.

I'm wondering:
- Is my guess correct, or did I miss something obvious?
- What's the plan for supporting general statements in a CodeBlock?
- Is there any workaround?
