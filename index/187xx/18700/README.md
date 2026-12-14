# 18700: Undefined function and commutative assumption

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18700](https://github.com/sympy/sympy/issues/18700) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2020-02-21 |
| **Updated** | 2020-02-22 |

## Body

Sympy v1.5.1.

I have a few examples and I'm not sure if the output is correct, so if I'm wrong please say so...

```
h = sp.Function("h")
h.is_commutative

>>> <property at 0x7fd434158230>
```
Here I was expecting `None`, after all I didn't set the property.

Now I apply the undefined function (with unset commutative property) to some arguments: the commutative nature has been correctly determined from its arguments.

```
a = sp.Symbol("a")
b = sp.Symbol("b", commutative=False)
print(h(a).is_commutative, h(b).is_commutative, h(a, b).is_commutative)

>>> True False False
```

Now I set the commutative property of the undefined function to `False`. The output appears good to me.

```
h = sp.Function("h", commutative=False)
print(h.is_commutative, h(a).is_commutative, h(b).is_commutative, h(a, b).is_commutative)

>>> False False False False
```

However, if I set the commutative property of the undefined function to `True`:

```
h = sp.Function("h", commutative=True)
print(h.is_commutative, h(a).is_commutative, h(b).is_commutative, h(a, b).is_commutative)

>>> True True True True
```

I was expecting `h(b).is_commutative, h(a, b).is_commutative` to be both `False`, since `b` is non-commutative.

Seems like that if the commutative property is set on the undefined function it will not check the commutative nature of the arguments. Is this the way it is supposed to work? 
