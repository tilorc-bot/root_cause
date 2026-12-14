# 8141: Scalar simplication (SymPy and Theano)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8141](https://github.com/sympy/sympy/issues/8141) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2014-09-29 |
| **Updated** | 2019-03-24 |

## Body

Dear all,
To be honest, I'm not sure if it is an issue of SymPy...

I read [an interesting post](http://matthewrocklin.com/blog/work/2013/03/28/SymPy-Theano-part-2/) by @mrocklin, and tried example on my laptop with the latest SymPy (0.7.5) and Theano (0.6.0). I found that the _count of algebraic operations were too large_. Normally, the latest version should have been more efficient than the version released a year ago, or ?

---
### The result in the post (the version of SymPy released a year ago)

Theano Only ::
Operations:                              40
Operations after Theano Simplification:  21

SymPy + Theano ::
Operations:                              13
Operations after Theano Simplification:  10
### The result on my laptop (SymPy 0.7.5)

Theano Only ::
Operations:                              156 **(Why so large?)**
Operations after Theano simplification:  15

SymPy + Theano ::
Operations:                              13
Operations after Theano simplification:  10

---

``` python
# -*- coding: utf-8 -*-
""" SymPy and Theano
Lesson 2. Scalar Simplification

Project        count of algebraic operations
SymPy          27
Theano         24
SymPy + Theano 24
"""
from sympy import latex, pprint, simplify

from sympy.physics.hydrogen import R_nl
from sympy.abc import x
n, l, Z = 6, 2, 6
expr = R_nl(n, l, x, Z)

# count algebraic operations
from sympy import count_ops
pprint(expr)
print('Operations: ' + str(count_ops(expr)))
pprint(expr.diff(x))
print('Operations: ' + str(count_ops(expr.diff(x))))
pprint(simplify(expr.diff(x)))
print('Operations: ' + str(count_ops(simplify(expr.diff(x)))))

# An unevaluated derivative object. We will end up passing this to Theano so that
# it computes the derivative on its own.
from sympy import Derivative
pprint(Derivative(expr, x)) # an unevaluated derivative

# Experiment
from sympy.printing.theanocode import theano_code
import theano

def fgraph_of(*exprs):
    """ Transform SymPy expressions into Theano Computation """
    outs = map(theano_code, exprs)
    ins = theano.gof.graph.inputs(outs)
    ins, outs = theano.gof.graph.clone(ins, outs)
    return theano.gof.FunctionGraph(ins, outs)

def theano_simplify(fgraph):
    """ Simplify a Theano Computation """
    mode = theano.compile.get_default_mode().excluding("fusion")
    fgraph = fgraph.clone()
    mode.optimizer.optimize(fgraph)
    return fgraph

def theano_count_ops(fgraph):
    """ Count the number of Scalar operations in a Theano Computation """
    return len(filter(lambda n: isinstance(n.op, theano.tensor.Elemwise),
                      fgraph.apply_nodes))

exprs = [Derivative(expr, x),    # derivative computed in Theano
         simplify(expr.diff(x))] # derivative computed in SymPy, also sympy-simplified

for expr in exprs:
    fgraph = fgraph_of(expr)
    simp_fgraph = theano_simplify(fgraph)
    pprint(expr)
    print('Operations:                             ' +
            str(theano_count_ops(fgraph)))
    print('Operations after Theano simplification: ' +
            str(theano_count_ops(simp_fgraph)))
```

---

Thanks in advance!
gundamlh

