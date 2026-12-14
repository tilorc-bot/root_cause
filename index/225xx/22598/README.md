# 22598: Add Guide to Parsing Solutions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22598](https://github.com/sympy/sympy/issues/22598) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2021-12-04 |
| **Updated** | 2021-12-08 |

## Body

Add a Guide page on Parsing Solved Results to the documentation.

A [concept for the guide is drafted in the wiki](https://github.com/sympy/sympy/wiki/Guide:-Parsing-solved-results) and shown below. At this time, I'd appreciate any high-level feedback on the content and narrative--I'm sure the wording, code, etc. are not in final form.

# Parsing Solved Results
* Why: You want to programmatically extract information from solved results
* Example: 
    * To solve: 10*x >= 5, 10*x <= 7
    * Solved: (1/2 <= x) & (x <= 7/10)
    * Extract bounds of x: 1/2 and 7/10
* Structure of solved results
    * SymPy solved results contain atoms, for example (1/2 <= x) and (x <= 7/10)
    * These atoms can be programmatically accessed to extract desired values
* How:
    * Import SymPy modules
    * from sympy import parse_expr, solve
    * Set up inequality strings:
        * \>>> inequality_str1 = '10*x >= 5'
        * \>>> inequality_str2 = '10*x <= 7'
    * Parse into inequalities that SymPy understands:
        * \>>> inequality1 = parse_expr(inequality_str1)
        * \>>> inequality2 = parse_expr(inequality_str2)
    * Solve:
        * \>>> eq = solve([inequality1, inequality2])
        * \>>> eq
        * (1/2 <= x) & (x <= 7/10)
        * Notice that SymPy has automatically reduced the fraction 5/10 to 1/2.

    * Extract information using .atoms(), which returns the set of all the atoms
    * Without any arguments, .atoms() returns all indivisible entities (once) in the solved result:
        * \>>> eq.atoms()
        * {x, 7/10, 1/2}
    * In this case, we want to extract information about the relations, so we use the Relations argument for .atoms() to preserve the relations:
        * \>>> from sympy.core.relational import Relational
        * \>>> rel = eq.atoms(Relational)
        * \>>> rel
        * {1/2 <= x, x <= 7/10}
    * Now we can extract information about the atoms:
        * \>>> for atom in rel:
            * \>>> print(atom)
        * 1/2 <= x
        * x <= 7/10
    * A [Relational atom](https://docs.sympy.org/dev/modules/core.html?highlight=lhs#sympy.core.relational.Relational), for example 1/2 <= x, has three named properties of interest:
        * lhs: the left hand side of the relation, for example 1/2 (value)
        * rel_op: the relational operator, for example '<=' (string)
        * rhs: the right hand side of the relation, for example x (symbol)
    * So we can get the three parts of each atom:
        * \>>> for atom in rel:
            * \>>> print([atom.lhs, atom.rel_op, atom.rhs])
        * [1/2, '<=', x]
        * [x, '<=', 7/10]
    * For this purpose, we want to extract the values (1/2 and 7/10), not the symbol (x). To ensure the symbol is always on the left side, we get the [canonical](https://docs.sympy.org/dev/modules/core.html?highlight=canonical#sympy.core.relational.Relational.canonical) form of each relational atom using .canonical:
        * \>>> for atom in rel:
	        * \>>> print(atom.canonical)	
        * x >= 1/2
        * x <= 7/10
    * Now we can extract the values:
        * \>>> for atom in rel:
            * \>>> print(atom.canonical.rhs)
        * 1/2
        * 7/10
* We can also extract atoms of given types:
    * Numbers:
        * \>>> from sympy import Number
        * \>>> eq.atoms(Number)
        * {7/10, 1/2}
    * Symbols:
        * \>>> from sympy import Symbol
        * \>>> eq.atoms(Symbol)
        * {x}
