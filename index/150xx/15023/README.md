# 15023: Assumption is wrong for undefined function with boolean arguments

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15023](https://github.com/sympy/sympy/issues/15023) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2018-08-03 |
| **Updated** | 2019-02-01 |

## Body

It looks like if you have an undefined function with a boolean argument, the assumption for is_real after joining it with the Mul clause is incorrect.  For instance:

```
In [71]: sympy.sympify('x * foo(x > 2, 2.)').is_real
False
```
I do not think sympy can make assumption for what the foo() function is going to return (so no assumption should be made).  This causes, for instance, the Min function to fail like this:

```
----> 1 sympy.sympify('Min(1., x * foo(x > 2, 2.))')

.../lib/python2.7/site-packages/sympy/core/sympify.pyc in sympify(a, locals, convert_xor, strict, rational, evaluate)
    366     try:
    367         a = a.replace('\n', '')
--> 368         expr = parse_expr(a, local_dict=locals, transformations=transformations, evaluate=evaluate)
    369     except (TokenError, SyntaxError) as exc:
    370         raise SympifyError('could not parse %r' % a, exc)

.../lib/python2.7/site-packages/sympy/parsing/sympy_parser.pyc in parse_expr(s, local_dict, transformations, global_dict, evaluate)
    948         code = compile(evaluateFalse(code), '<string>', 'eval')
    949
--> 950     return eval_expr(code, local_dict, global_dict)
    951
    952

.../lib/python2.7/site-packages/sympy/parsing/sympy_parser.pyc in eval_expr(code, local_dict, global_dict)
    861     """
    862     expr = eval(
--> 863         code, global_dict, local_dict)  # take local objects in preference
    864
    865     return expr

<string> in <module>()

.../lib/python2.7/site-packages/sympy/functions/elementary/miscellaneous.pyc in __new__(cls, *args, **assumptions)
    348         # also reshape Max(a, Max(b, c)) to Max(a, b, c)
    349         try:
--> 350             args = frozenset(cls._new_args_filter(args))
    351         except ShortCircuit:
    352             return cls.zero

.../lib/python2.7/site-packages/sympy/functions/elementary/miscellaneous.pyc in _new_args_filter(cls, arg_sequence)
    521                     arg.is_number and
    522                     not arg.is_comparable):
--> 523                 raise ValueError("The argument '%s' is not comparable." % arg)
    524
    525             if arg == cls.zero:

ValueError: The argument 'x*foo(x > 2, 2.0)' is not comparable.
```

If the argument is not a boolean clause, it seems to be fine (the is_real is None):

```
In [72]: sympy.sympify('x * foo(3., 2.)').is_real
```

This used to work before and I can't seem to find a way to work around this.  Any suggestion is welcomed.

