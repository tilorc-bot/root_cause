# 25558: Error mixing latex() with Unevaluated Substitutions 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25558](https://github.com/sympy/sympy/issues/25558) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-08-21 |
| **Updated** | 2023-08-25 |

## Body

Here is a simplified example of an error I'm getting. I would like SymPy to give me the latex expression for `2 \times 3` or any multiplication latex symbol for that matter. 
 

```python
import sympy as sp
a = sp.symbols('a')

with sp.evaluate(False):
    f = 2*a
    print(sp.latex(f.subs(a,3))) # ValueError: expected dimension or 1
```

Instead I'm getting a `# ValueError: expected dimension or 1`. Here is the more complex example I'm trying to run. It's to demonstrate matrix multiplication and generate the latex accordingly. 

```python
import sympy as sp

a, b, c, d, e, f, g, h = sp.symbols('a b c d e f g h')
A = sp.Matrix([[a, b], [c, d]])
B = sp.Matrix([[e, f], [g, h]])

with sp.evaluate(False):
    AB = A.multiply(B).subs([(a,2), (b,0), (c,0), (d,2), (e,1), (f,0.5), (g,0), (h,-1)])
    print(AB) # fine
    print(sp.latex(AB)) # ValueError: expected dimension or 1
```

Thanks! Any advisement would help immensely. 
