# 14063: Codegen: float type and float functions in c

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14063](https://github.com/sympy/sympy/issues/14063) |
| **State** | open |
| **Labels** | `utilities.codegen` |
| **Opened** | 2018-02-01 |
| **Updated** | 2018-03-16 |

## Body

To get codegen to use float types AND float functions in c I had to do the following:

```python
from sympy.utilities.codegen import codegen, get_code_generator, default_datatypes
from sympy.codegen.ast import real, float32

cg = get_code_generator('c', project='example', standard='c99') #note project must be specified here
cg.printer.type_aliases[real] = float32 #makes the functions correct (cosf instead of cos)
default_datatypes["float"].cname = "float" #makes the data-type correct (float instead of double)

codegen(
       	functions,
	prefix="demo",
       	to_files=True,
	code_gen=cg
       	)
```

Is this the "right" way go about this? Could this be an option on codegen to save someone else the pain i the future?

Unrelated rant:
No offence to anyone but I found the code to be very convoluted and hard to follow. Figuring this out took me several hours...more likely a personal problem but whew that was annoying.
