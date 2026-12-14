# 23993: FunctionDefinition with Indexed does not provide valid code

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23993](https://github.com/sympy/sympy/issues/23993) |
| **State** | open |
| **Labels** | `codegen`, `printing` |
| **Opened** | 2022-08-30 |
| **Updated** | 2022-09-22 |

## Body

I think something like this should work, but

```python
from sympy import IndexedBase, Idx, Symbol
i = Idx('i', 5)
B = IndexedBase('B', (5,5), real = True)
x = Symbol('x', real = True)
from sympy import ccode, fcode
from sympy.codegen.ast import FunctionDefinition, Return, CodeBlock, Assignment, real

code = CodeBlock(Assignment(x, B[i,i]), Return(x))
function = FunctionDefinition(real, 'trace', code.free_symbols, code)

print('fortran:')
print(fcode(function, standard = 2008))
print('c:')
print(ccode(function))
```
gives
```
fortran:
      real*8 function trace(B(i, i), i, B)
      real*8 :: B(i, i)
      integer*4 :: i
      real*8 :: B
      x = 0
      do i = 1, 5
         x = x + B(i, i)
      end do
      trace = x
      end function
c:
double trace(double B[6*i], int i, double B){
   x = 0;
   for (int i=0; i<5; i++){
      x = x + B[6*i];
   };
   return x;
}
```
Ideally it would give something like:

```
fortran:
      real*8 function trace(B)
      integer*4 :: i
      real*8, dimension(5,5) :: B
      x = 0
      do i = 1, 5
         x = x + B(i, i)
      end do
      trace = x
      end function
c:
double trace(double B[]){
   x = 0;
   for (int i=0; i<5; i++){
      x = x + B[6*i];
   };
   return x;
}
```

Maybe `CodeBlock` needs a `parameters` attribute (instead of using `free_symbols`). Although it is not clear if `i` is an unused variable, it would depend on whether we use `Contract = True/False` in `ccode`/`fcode`.
I'm not sure why it isn't writing a good variable declaration for the "array-like" variables.
