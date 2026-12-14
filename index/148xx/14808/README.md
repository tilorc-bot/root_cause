# 14808: codegen changes pickle representation of an object

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14808](https://github.com/sympy/sympy/issues/14808) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2018-06-19 |
| **Updated** | 2019-02-09 |

## Body

Consider the code

    import sympy as sp, hashlib, pickle, copy
    from sympy.utilities.codegen import codegen

    e1 = sp.symbols("x1")
    e2 = copy.deepcopy(e1)
    e3 = sp.Symbol(e1.name)

    args = [e1]

    h1a = hashlib.sha256(pickle.dumps(e1)).hexdigest()
    h1b = hashlib.sha256(pickle.dumps(e2)).hexdigest()
    h1c = hashlib.sha256(pickle.dumps(e2)).hexdigest()

    res = codegen(("M1_00", e1), "C", "M1_00", argument_sequence=args)

    h2a = hashlib.sha256(pickle.dumps(e1)).hexdigest()
    h2b = hashlib.sha256(pickle.dumps(e2)).hexdigest()
    h2c = hashlib.sha256(pickle.dumps(e3)).hexdigest()

    w1 = sp.Symbol(e1.name)
    h3 = hashlib.sha256(pickle.dumps(w1)).hexdigest()

    print("\n".join([h1a, h1b, h1c, "<call to codegen>", h2a, h2b, h2c, h3]))

This produces the output

> 0dd7219d3a32531626eebd59901d785fb903584bda9083f43dd6a35fa88a901d
> 0dd7219d3a32531626eebd59901d785fb903584bda9083f43dd6a35fa88a901d
> 0dd7219d3a32531626eebd59901d785fb903584bda9083f43dd6a35fa88a901d
> \<call to codegen\>
> 0db55a4c04770c9bca87088b5ff8d2d3d29bdae77c8409a69f9bf5a817b07eb5
> 0db55a4c04770c9bca87088b5ff8d2d3d29bdae77c8409a69f9bf5a817b07eb5
> 0db55a4c04770c9bca87088b5ff8d2d3d29bdae77c8409a69f9bf5a817b07eb5
> 0db55a4c04770c9bca87088b5ff8d2d3d29bdae77c8409a69f9bf5a817b07eb5

This means the pickle representation of the expression `e1` is changed inside of `codegen`. 
Questions:
1. Is this intended?
2. Is there a possibility to get the original pickle representation after the expression has been passed to `codegen`? Copying it before seems not work (see code above).

Background: I use the hash of the pickle representation of a (possibly large) expression to determine whether it already has been converted. This is much faster than converting the expression to a string (and hashing that one).
