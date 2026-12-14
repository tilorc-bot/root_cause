# 15715: sympify does not recognize indexed expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15715](https://github.com/sympy/sympy/issues/15715) |
| **State** | open |
| **Labels** | `core`, `core.sympify` |
| **Opened** | 2018-12-31 |
| **Updated** | 2020-06-01 |

## Body

Thanks in advance for your time. Sympy is great software.
Here is the problem:
`sympify('A[1]')
`
yields an error because ...'Symbol' object does not support indexing
which indicates that A is not recognized as an indexed object.

If we tell sympify what A is by using the` locals` argument the error disappears.

sympify('A[1]',locals={'A':IndexedBase('A')})

So in principle, one could always  evaluate one's expressions in order (defining the indexed variables first)

That is, however, a bit contrary to the intention of sympify as I understand it:
'sympify' should be able to make sense of ANY string that defines a sympy expression. (At least if that definition is unique)

It seemed possible  to parse the string argument and find the indexed expressions by looking for something like NAME + "[ " extending:

`sympy/parsing/sympy_parser.py`

So I created a simple implementation: 

In `sympy/parsing/sympy_parser.py`I created a simple filter function similar to auto_symbol and added it to the standard_transformations tuple before auto_symbol, so that it is run before by stringify_expression. 

```
def auto_IndexedBase(tokens, local_dict, global_dict):
    """Inserts calls to ``IndexedBase`` for undefined indexed variables."""
    result = []
    prevTok = (None, None)

    tokens.append((None, None))  # so zip traverses all tokens
    for tok, nextTok in zip(tokens, tokens[1:]):
        tokNum, tokVal = tok
        nextTokNum, nextTokVal = nextTok
        if tokNum == NAME and nextTokVal=='[':
            name = tokVal
            result.extend([
                (NAME, 'IndexedBase'),
                (OP, '('),
                (NAME, repr(str(name))),
                (OP, ')'),
            ])
        else:
            result.append((tokNum, tokVal))

        prevTok = (tokNum, tokVal)

    return result
```

which solves the problem of recognition. After this change sympify('A[1]+5') worked without error.

Unfortunately it also does not give an error for this example.
`sympify("A[1,1]+A[1]") `
which should report a rank mismatch between the first and the second definition.
I have solved this problem also (not in the above code) by remembering the rank of the first indexed expression.

It will however never be possible to defer the full definition of the indices from an expression of the above form. 
`sympify` can of course not determine if A[5,5] is invalid if  A is a 4x4 matrix 
(without being informed about this via the 'locals' argument of cause)  

So the question is, if automatically detecting `Indexed 
` is desired. I can make the following tests work:

```
    # usually the shape cannot be derived from the string
    assert sympify('B[1]') == IndexedBase('B')[1]
        
    # but if the shape information is present in the locals
    # it should be honored and not replaces
    assert sympify('B[1]',locals={'B':IndexedBase('B',shape=(5))}).shape == (5,)
        
    # it could also be used to check if the new B has  incompatible shape (1,2) with the B in locals which has shape (5,)
    raises(AssertionError, lambda:sympify('B[1,2]',locals={'B':IndexedBase('B',shape=(5))}) )
   
    # this should also be detected if no previous definition is available in locals but the shapes of the same variable
    # contradict each other in the same expression: B[1,2],B[1] should also raise an exception
    raises(AssertionError, lambda:sympify('B[1,2],B[1]'))
        
    #nested expressions should work
    assert(sympify('B[C[1,3]]')==IndexedBase('B')[IndexedBase('C')[1,3]])
```
What do you think?

Cheers
Markus

 

