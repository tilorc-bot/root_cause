# 17513: Problems with printing with multiple parentheses

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17513](https://github.com/sympy/sympy/issues/17513) |
| **State** | open |
| **Labels** | `core.sympify`, `printing.mathml` |
| **Opened** | 2019-08-26 |
| **Updated** | 2026-11-12 |

## Body

I wrote code like below.

```
from sympy import *
from sympy.printing.mathml import mathml

value = ("((5+1)+(3+2))")
print(mathml(sympify(value,evaluate=False),printer='presentation'))
```

Then, the following MathML code is output.

`<mrow><mn>1</mn><mo>+</mo><mn>2</mn><mo>+</mo><mn>3</mn><mo>+</mo><mn>5</mn></mrow>
`

When this code is displayed on HTML, it looks like this.

![キャプチャ](https://user-images.githubusercontent.com/25397469/63667745-dbd8e480-c80f-11e9-9b02-2140886a9c23.JPG)

I want to display ((5 + 1) + (3 + 2)). 
However, in reality, it will be displayed as 1 + 2 + 3 + 5.

There seems to be a problem that the code does not work well if there are parentheses in the parentheses.
