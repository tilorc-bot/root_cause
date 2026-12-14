# 7767: codegen does not 'escape' latex code in symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7767](https://github.com/sympy/sympy/issues/7767) |
| **State** | open |
| **Labels** | `utilities.codegen` |
| **Opened** | 2014-07-22 |
| **Updated** | 2016-03-18 |

## Body

This test (created by me) fails because the codegen does not handle symbols with latex commands.

``` py
def test_simple_c_code_with_latex_symbols():
    x, y, z = symbols('x_{\mu}, y_1, \Gamma')
    expr = (x + y)*z
    routine = Routine("test", expr)
    code_gen = CCodeGen()
    source = get_string(code_gen.dump_c, [routine])
    expected = (
        "#include \"file.h\"\n"
        "#include <math.h>\n"
        "double test(double Gamma, double x_mu, double y_1) {\n"
        "   return Gamma*(x_mu + y_1);\n"
        "}\n"
    )
    assert source == expected
```

The return value of `get_string` is 

``` c
#include "file.h"
#include <math.h>
double test(double \Gamma, double x_{\mu}, double y_1) {
   return \Gamma*(x_{\mu} + y_1);
}
```

Is there a function in the sympy source code to 'escape' the latex code in sympy symbols?

