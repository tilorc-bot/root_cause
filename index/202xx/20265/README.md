# 20265: Travis tests are failing on master

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20265](https://github.com/sympy/sympy/issues/20265) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2020-10-15 |
| **Updated** | 2020-11-19 |

## Body

```
________________________________________________________________________________
________________ sympy/parsing/tests/test_c_parser.py:test_bool ________________
Traceback (most recent call last):
  File "/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/sympy-1.8.dev0-py3.7.egg/sympy/testing/runtests.py", line 1340, in _timeout
    function()
  File "/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/sympy-1.8.dev0-py3.7.egg/sympy/parsing/tests/test_c_parser.py", line 871, in test_bool
    res1 = SymPyExpression(c_src1, 'c').return_expr()
  File "/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/sympy-1.8.dev0-py3.7.egg/sympy/parsing/sym_expr.py", line 108, in __init__
    self._expr = parse_c(source_code)
  File "/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/sympy-1.8.dev0-py3.7.egg/sympy/parsing/c/c_parser.py", line 1088, in parse_c
    src = converter.parse_str(source, flags = [])
  File "/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/sympy-1.8.dev0-py3.7.egg/sympy/parsing/c/c_parser.py", line 194, in parse_str
    self._py_nodes.append(self.transform(child))
  File "/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/sympy-1.8.dev0-py3.7.egg/sympy/parsing/c/c_parser.py", line 227, in transform
    result = handler(node)
  File "/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/sympy-1.8.dev0-py3.7.egg/sympy/parsing/c/c_parser.py", line 339, in transform_var_decl
    t.spelling for t in node.get_tokens()
NotImplementedError: Given variable declaration "bool a = true" is not possible to parse yet!
________________________________________________________________________________
______________ sympy/parsing/tests/test_c_parser.py:test_var_decl ______________
Traceback (most recent call last):
  File "/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/sympy-1.8.dev0-py3.7.egg/sympy/testing/runtests.py", line 1340, in _timeout
    function()
  File "/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/sympy-1.8.dev0-py3.7.egg/sympy/parsing/tests/test_c_parser.py", line 3589, in test_var_decl
    res30 = SymPyExpression(c_src30, 'c').return_expr()
  File "/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/sympy-1.8.dev0-py3.7.egg/sympy/parsing/sym_expr.py", line 108, in __init__
    self._expr = parse_c(source_code)
  File "/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/sympy-1.8.dev0-py3.7.egg/sympy/parsing/c/c_parser.py", line 1088, in parse_c
    src = converter.parse_str(source, flags = [])
  File "/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/sympy-1.8.dev0-py3.7.egg/sympy/parsing/c/c_parser.py", line 194, in parse_str
    self._py_nodes.append(self.transform(child))
  File "/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/sympy-1.8.dev0-py3.7.egg/sympy/parsing/c/c_parser.py", line 227, in transform
    result = handler(node)
  File "/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/sympy-1.8.dev0-py3.7.egg/sympy/parsing/c/c_parser.py", line 339, in transform_var_decl
    t.spelling for t in node.get_tokens()
NotImplementedError: Given variable declaration "bool a = false" is not possible to parse yet!
________________________________________________________________________________
________________ sympy/parsing/tests/test_c_parser.py:test_int _________________
Traceback (most recent call last):
  File "/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/sympy-1.8.dev0-py3.7.egg/sympy/testing/runtests.py", line 1340, in _timeout
    function()
  File "/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/sympy-1.8.dev0-py3.7.egg/sympy/parsing/tests/test_c_parser.py", line 300, in test_int
    value=Integer(1)
AssertionError
________________________________________________________________________________
_______________ sympy/parsing/tests/test_c_parser.py:test_float ________________
Traceback (most recent call last):
  File "/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/sympy-1.8.dev0-py3.7.egg/sympy/testing/runtests.py", line 1340, in _timeout
    function()
  File "/home/travis/miniconda/envs/test-environment/lib/python3.7/site-packages/sympy-1.8.dev0-py3.7.egg/sympy/parsing/tests/test_c_parser.py", line 759, in test_float
    value=Float('1.0', precision=53)
AssertionError
 tests finished: 4389 passed, 2 failed, 78 skipped, 80 expected to fail, 
2 expected to fail but passed, 2 exceptions, in 245.43 seconds 
DO *NOT* COMMIT!
Traceback (most recent call last):
  File "<stdin>", line 93, in <module>
Exception: Tests failed
```
