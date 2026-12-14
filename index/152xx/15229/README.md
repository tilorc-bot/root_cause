# 15229: (NumPy)Printer does not handle contracted indices in Indexed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15229](https://github.com/sympy/sympy/issues/15229) |
| **State** | open |
| **Labels** | `printing`, `utilities.lambdify` |
| **Opened** | 2018-09-13 |
| **Updated** | 2018-10-24 |

## Body

I apologize if this is a known issue but I couldn't find it.

Consider the following (using sympy 1.2):
```python
A_mat = np.array([[1, 1, 1], [0, 2, 5], [2, 5, -1]])
y_vec = np.array([6, -4, 27])
x_vec = np.array([5., 3., -2.])

x, a = symbols('x, a', cls=IndexedBase)
i, j = symbols('i, j', range=len(x_vec), cls=Idx)
y=  a[i, j] * x[j]

from sympy.printing.pycode import NumPyPrinter as Printer
from sympy.utilities.lambdify import lambdastr
lstr = lambdastr([a, x, i, j], y, printer=Printer, dummify=False)
print(lstr)
```
prints 
```
lambda a,x,i,j: (a[i, j]*x[j])
```
This makes sense, but is not the desired result. I therefore wrote a function which simply replaces implicit sums by explicit sums, such that the result becomes `y=  Sum(a[i, j] * x[j], j)`. But then we get:
```python
y=  Sum(a[i, j] * x[j], j)
lstr = lambdastr([a, x, i], y, printer=Printer, dummify=False)
print(lstr)
```
prints 
```
lambda a,x,i: ((builtins.sum(a[i, j]*x[j] for j in range(0, 2+1))))
```
Better, but I'm a bit supriced by the `builtins.sum` when asking for a numpy implementation. For bigger tensors, this will not have good performance. Instead, I think the correct replacement is `numpy.tensordot`.

Therefore, instead of replacing the implicit sum by `Sum`, I now replace by the following new object:
```python
class IndexedMul(sympy.Mul):
    """
    Represent the multiplication of Indexed terms. Behaves exactly like a `Mul`,
    except that it is printed into a tensordot over the relevant indices.
    """
    def __new__(cls, *args, contracted, **options):
        return super(IndexedMul, cls).__new__(cls, *args, **options)

    def __init__(self, *args, contracted, **options):
        self.contracted = contracted
        return super(IndexedMul, self).__init__()

    def _sympystr(self, printer, *args, **kwargs):
        """
        This object should be printed as a tensordot.
        """
        basestr = 'tensordot({0}, {1}, axes={2})[{3}]'
        # give the Indexed to be dotted a simpler name
        a = self.args[0]
        b = self.args[1]
        # Identify the axes to be contracted
        summed_a = [axis for axis, index in enumerate(a.indices) if index in self.contracted]
        summed_b = [axis for axis, index in enumerate(b.indices) if index in self.contracted]
        sum_axes = (summed_a, summed_b)
        # We need the uncontracted as well, as these become indices on the resulting tensor.
        uncontracted = [index for index in a.indices + b.indices if index not in self.contracted]
        uncontracted_str = ','.join(str(i) for i in uncontracted)
        # build the result and doprint
        funcstr = basestr.format(a.base, b.base, sum_axes, uncontracted_str)
        return printer.doprint(funcstr)

    _numpycode = _sympystr
```
In `sympy 1.1.1` this works as desired, and prints: (In sympy 1.2 this raises a `TypeError`, but that is not the main story here so I'll pretend that didn't happen.)
```
lambda a,x,i: (tensordot(x, a, axes=([0], [1]))[i])
```
Also, it gives the correct result when evaluated:
```
>>> func = lambdify([a, x, i], implicit_to_explicit_sums(model_dict[y[i]]))
>>> print(func(a=A_mat, x=x_vec, i=...))
[ 6. -4. 27.]
```
I therefore think that the printing of `Mul` could be made to have this behavior for expressions containing `Indexed` contractions. This will greatly enhance performance.

If people agree and can point me in the right direction, I wouldn't mind making a PR out of this, but I'm a `sympy` novice so I would need adult supervision.

(p.s. I know that in this code there are some things I didn't consider yet, it's a first draft. Not least of which what happens when more than two `Indexed` are multiplied.)
