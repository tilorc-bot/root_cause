# 25616: Wrong result in the Kronecker product with evaluate=False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25616](https://github.com/sympy/sympy/issues/25616) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-09-01 |
| **Updated** | 2023-09-02 |

## Body

```python
import sympy as sym
```


```python
with sym.evaluate(False):
    A = sym.Matrix([[sym.sin(sym.Integer(i)*sym.Integer(j)*sym.pi/sym.Integer(3)) for i in range(1,3)] for j in range(1,3)])
A
```

Matrix([
[sin(((1*1)*pi)/3), sin(((2*1)*pi)/3)],
[sin(((1*2)*pi)/3), sin(((2*2)*pi)/3)]])

```python
B1 = sym.kronecker_product(A,A)
B1.evalf()
```

Matrix([
[0.75,  0.75,  0.75,  0.75],
[0.75, -0.75,  0.75, -0.75],
[0.75,  0.75, -0.75, -0.75],
[0.75, -0.75, -0.75,  0.75]])


```python
with sym.evaluate(False):
    B2 = sym.kronecker_product(A, A)
B2.evalf()
```

Matrix([
[0.75, 0.75, 0.75, 0.75],
[0.75, 0.75, 0.75, 0.75],
[0.75, 0.75, 0.75, 0.75],
[0.75, 0.75, 0.75, 0.75]])

As you can see $B1 \neq B2$, even though the latter differs only in that it was evaluated later.

