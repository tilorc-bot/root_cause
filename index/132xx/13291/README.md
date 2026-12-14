# 13291: Use Mathematica complexity function in simplify()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13291](https://github.com/sympy/sympy/issues/13291) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2017-09-09 |
| **Updated** | 2019-02-28 |

## Body

Here is MMA complexity function (see [here](https://reference.wolfram.com/language/ref/ComplexityFunction.html?q=ComplexityFunction) at "Properties & Relations")

```mathematica
SimplifyCount[p_]:=With[{hd=Head[p]},
  Which[
    hd === Symbol, 1,  
    hd === Integer, If[ p === 0, 
                        1, 
                        Floor[N[Log[2, Abs[p]] / Log[2,10] ]] + If[ Positive[p], 1, 2 ]
                      ],
    hd === Rational, SimplifyCount[Numerator[p]] + SimplifyCount[Denominator[p]] + 1,
    hd === Complex, SimplifyCount[Re[p]] + SimplifyCount[Im[p]] + 1,
    NumberQ[p], 2,
    True, SimplifyCount[Head[p]] + If[Length[p] == 0, 
                                       0, 
                                       Plus @@(SimplifyCount /@ (List@@p))
                                     ]
  ]
]
```
It has some advantages and gives more control than the measure currently used by `simplify()`, I think.
Do you think it is worth to implement it (or an improved version) as the default measure? Maybe using the Symengine backend?

