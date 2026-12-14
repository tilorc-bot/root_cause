# 23301: Numerical operation on Sympy floats with Numpy arrays gives objects of dtype='O'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23301](https://github.com/sympy/sympy/issues/23301) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2022-03-31 |
| **Updated** | 2022-04-02 |

## Body

On Sympy version 1.9 and 1.8 a substraction of Sympy float with Numpy array gives a Numpy array with dtype('O'). 

``` python

In [24]: type(sym.Float(5) - np.array([4]))

Out[24]: numpy.ndarray

In [25]: (sym.Float(5) - np.array([4])).dtype

Out[25]: dtype('O')
````
The object type becomes problematic further down the line where a numerical type is expected. 

This is behaviour is different from the operation when a standard python float is used:
``` python
type((float(5) - np.array([4])))
Out[26]: numpy.ndarray

(float(5) - np.array([4])).dtype
Out[27]: dtype('float64')
```
Is this behaviour for numerical operations intented?
In previous Sympy versions (e.g. 1.1.1) this is not standard behaviour.
``` python
sym.__version__
Out[14]: '1.1.1'

type((sym.Float(5) - np.array([4])))
Out[15]: sympy.core.numbers.Float
```
So even if this behaviour is intended, at the very best it is not backwards compatible which might be an issue as well. 

