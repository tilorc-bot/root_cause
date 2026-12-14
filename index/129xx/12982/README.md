# 12982: Couple of Problems with Set Product

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12982](https://github.com/sympy/sympy/issues/12982) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2017-07-17 |
| **Updated** | 2019-03-06 |

## Body

I'm trying to evaluate an expression over {0,1}^n where n is unknown. To do this I have defined as follows

```
n = sp.symbols('n', integer=True, positive=True)
hidden_configurations = binary_set**n
hidden_configurations
```
This gives me the following error:

```
/usr/local/lib/python3.5/dist-packages/sympy/sets/sets.py in __pow__(self, exp)
    570     def __pow__(self, exp):
    571         if not sympify(exp).is_Integer and exp >= 0:
--> 572             raise ValueError("%s: Exponent must be a positive Integer" % exp)
    573         return ProductSet([self]*exp)
    574 

ValueError: n: Exponent must be a positive Integer
```

which is weird since I defined `n` as exactly a positive integer.

Oddly, when I evaluate 

`sp.sympify(n).is_integer` I get True, but `sp.sympify(n).is_Integer` is False, what exactly does capitalizing the I in integer change here? I cannot seem to find any documentation on it.

secondly, when I just comment out that check I get 

```
/usr/local/lib/python3.5/dist-packages/sympy/sets/sets.py in __pow__(self, exp)
    571         #if not sympify(exp).is_integer and exp >= 0:
    572         #    raise ValueError("%s: Exponent must be a positive Integer" % exp)
--> 573         return ProductSet([self]*exp)
    574 
    575     def __sub__(self, other):

TypeError: can't multiply sequence by non-int of type 'Symbol'
```

 Can sympy even create such sets with unknown sizes?

