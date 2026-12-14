# 13823: Feature request: Explicit bitvector/bitarray type

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13823](https://github.com/sympy/sympy/issues/13823) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2018-01-02 |
| **Updated** | 2024-04-22 |

## Body

This is submitted as a follow up to https://github.com/sympy/sympy/issues/13821, in the hope that such an addition will be useful for SymPy.

Bitvector aka bitvect aka bit vector aka bitarray aka bit array is a well-known data type: https://en.wikipedia.org/wiki/Bit_array . One of its uses comes from the fact that it can be used to represent operations performed by binary computers, and thus to reason about processing they perform.

Bitvector is included as first-class in other math-related packages, e.g. Z3: https://rise4fun.com/z3/tutorialcontent/guide#h25

The idea of that type would be that it's both an integer and an array. Following operations would be defined on it:

1. Usually arithmetic operations, performed in modulo. As explained in #13821, this can be implemented using existing SymPy's Mod().
2. Bitwise operations: `&`, `|`, `^`, `<<`, `>>` (2 latter are shifts).
3. Extraction of sub-array and concatenation of bit arrays.


Motivation: it seems that many program analysis packages (I can name https://github.com/pfalcon/ScratchABlock, https://github.com/cea-sec/miasm, https://github.com/angr/claripy) implement modular integer simplification over C language operators in adhoc way, duplicating the implementation effort (and missing various simplifications). SymPy seems to a golden standard of a symbolic expression manipulation library, and support for bitvectors could allow to reuse its functionality in projects like above.


(Note that this is submitted to write down an idea and assess community interest. I do hope that this ticket can be left open to collect community feedback. I don't expect any immediate actions. Thanks.)

