# 8946: Raise AttributeError on sympify('arcot(a*n)*g*x', evaluate=False)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8946](https://github.com/sympy/sympy/issues/8946) |
| **State** | open |
| **Labels** | `core.sympify` |
| **Opened** | 2015-02-04 |
| **Updated** | 2018-01-31 |

## Body

Last master version

``` python
In [1]: from sympy import *

In [2]: sympify('arcot(a*n)*g*x')
Out[2]: g*x*arcot(a*n)

In [3]: sympify('arcot(a*n)*g*x', evaluate=False)
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
<ipython-input-3-dc6f3f3e9c1f> in <module>()
----> 1 sympify('arcot(a*n)*g*x', evaluate=False)

sympy/core/sympify.py in sympify(a, locals, convert_xor, strict, rational, evaluate)
    315     try:
    316         a = a.replace('\n', '')
--> 317         expr = parse_expr(a, local_dict=locals, transformations=transformations, evaluate=evaluate)
    318     except (TokenError, SyntaxError) as exc:
    319         raise SympifyError('could not parse %r' % a, exc)

sympy/parsing/sympy_parser.py in parse_expr(s, local_dict, transformations, global_dict, evaluate)
    816
    817     if not evaluate:
--> 818         code = compile(evaluateFalse(code), '<string>', 'eval')
    819
    820     return eval_expr(code, local_dict, global_dict)

sympy/parsing/sympy_parser.py in evaluateFalse(s)
    826     """
    827     node = ast.parse(s)
--> 828     node = EvaluateFalseTransformer().visit(node)
    829     # node is a Module, we want an Expression
    830     node = ast.Expression(node.body[0].value)

/System/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/ast.pyc in visit(self, node)
    239         method = 'visit_' + node.__class__.__name__
    240         visitor = getattr(self, method, self.generic_visit)
--> 241         return visitor(node)
    242
    243     def generic_visit(self, node):

/System/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/ast.pyc in generic_visit(self, node)
    295                 for value in old_value:
    296                     if isinstance(value, AST):
--> 297                         value = self.visit(value)
    298                         if value is None:
    299                             continue

/System/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/ast.pyc in visit(self, node)
    239         method = 'visit_' + node.__class__.__name__
    240         visitor = getattr(self, method, self.generic_visit)
--> 241         return visitor(node)
    242
    243     def generic_visit(self, node):

/System/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/ast.pyc in generic_visit(self, node)
    304                 old_value[:] = new_values
    305             elif isinstance(old_value, AST):
--> 306                 new_node = self.visit(old_value)
    307                 if new_node is None:
    308                     delattr(node, field)

/System/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/ast.pyc in visit(self, node)
    239         method = 'visit_' + node.__class__.__name__
    240         visitor = getattr(self, method, self.generic_visit)
--> 241         return visitor(node)
    242
    243     def generic_visit(self, node):

sympy/parsing/sympy_parser.py in visit_BinOp(self, node)
    872             new_node = ast.Call(
    873                 func=ast.Name(id=sympy_class, ctx=ast.Load()),
--> 874                 args=[self.visit(node.left), right],
    875                 keywords=[ast.keyword(arg='evaluate', value=ast.Name(id='False', ctx=ast.Load()))],
    876                 starargs=None,

/System/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/ast.pyc in visit(self, node)
    239         method = 'visit_' + node.__class__.__name__
    240         visitor = getattr(self, method, self.generic_visit)
--> 241         return visitor(node)
    242
    243     def generic_visit(self, node):

sympy/parsing/sympy_parser.py in visit_BinOp(self, node)
    880             if sympy_class in ('Add', 'Mul'):
    881                 # Denest Add or Mul as appropriate
--> 882                 new_node.args = self.flatten(new_node.args, sympy_class)
    883
    884             return new_node

sympy/parsing/sympy_parser.py in flatten(self, args, func)
    848         result = []
    849         for arg in args:
--> 850             if isinstance(arg, ast.Call) and arg.func.id == func:
    851                 result.extend(self.flatten(arg.args, func))
    852             else:

AttributeError: 'Call' object has no attribute 'id'
```

