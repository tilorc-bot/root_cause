# 14049: codegen C output of MatrixSymbol writes undefined behavior

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14049](https://github.com/sympy/sympy/issues/14049) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2018-01-30 |
| **Updated** | 2018-01-31 |

## Body

```python
from sympy import MatrixSymbol
from sympy.utilities.codegen import codegen

M = MatrixSymbol('M',2,1)
F = 2*M
codegen( ('example', F), "C", "bad_function", to_files=True )
```

generates

```c
double example(double *M) {

   double example_result;
   example_result[0] = 2*M[0];
   example_result[1] = 2*M[1];
   return example_result;

}
```

which is not ok in c as far as I know...I would expect something more like

```c
void example(double * example_result, double *M) {

   example_result[0] = 2*M[0];
   example_result[1] = 2*M[1];

}
```
