# 15336: autowrap doesn't handle CodeBlock

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15336](https://github.com/sympy/sympy/issues/15336) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2018-10-04 |
| **Updated** | 2018-10-04 |

## Body

Reported from the mailing list. autowrap handles CodeBlock naively:

```py
>>> f = autowrap(ast.CodeBlock(ast.Assignment(y,sym.sin(x))),backend='cython')
```

```py
wrapped_code_12.c:5:22: error: use of undeclared identifier 'y'
   autofunc_result = y = sin(x);
                     ^
1 error generated.
error: command '/usr/bin/clang' failed with exit status 1
```

I think probably `Assignment(x, Codeblock)` should learn to assign the last expression in the CodeBlock (or error if it isn't an assignable expression), and autowrap should use that. 

See also https://github.com/sympy/sympy/issues/10194. 

@bjodah what do you think? 
