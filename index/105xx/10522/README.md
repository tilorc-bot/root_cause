# 10522: ufuncify fails with complex numbers + matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10522](https://github.com/sympy/sympy/issues/10522) |
| **State** | open |
| **Labels** | `utilities.autowrap` |
| **Opened** | 2016-02-04 |
| **Updated** | 2016-02-12 |

## Body

I don't know if this is intentional or not, but ufuncify does not seem to handle complex numbers at all and complains that the symbol `I` is undeclared when compiling (with backend 'numpy'). By adding `#include <complex.h>` to the temporary output and changing `double` to `double complex` I was able to compile it manually by running the generated `setup.py` script, but this is of course a suboptimal solution. A simple example that fails is:

`f = ufuncify((a,), exp(I * a))`

Also, when trying to use a matrix as the expression, it doesn't even generate output but gives the error:
`CodeGenArgumentListError: ("Argument list didn't specify: out_8932729926928909049 ", [OutputArgument(out_8932729926928909049, Matrix([ <<insert long matrix expression here>> ]), out_8932729926928909049])`

Using f2py, I am able to generate some code, but it seems to assign the entire matrix to a dummy variable, although I am not well–versed in Fortran. But it produces something like:

```
subroutine autofunc(Dummy...)
...
REAL*8, intent(in), dimension(1:Dummy_884_885) :: V_ss_sigma__SnSn__2_909
INTEGER*4 :: Dummy_885_886

REAL*8 :: Matrix([ <<insert 1000 lines of matrix expression>> ])
do ...blahblahblah
```

It might be worth mentioning that this is a very real application where I'm using SymPy to generate generic numerical tight–binding hamiltonians (hermitian matrices) which are subsequently diagonalised using numpy. So far, lambdify actually does what I need, but it would be nice to be able to add a bit of speed on top of it by generating optimized code, especially if it is to be run on a cluster or supercomputer.

I use Python 3.5 and the latest SymPy (0.7.7.dev), numpy (1.10.4), etc. from PyPI on Arch Linux with GCC (5.3.0), but as far as I can tell from the SymPy source, this is a built-in restriction in the `ufuncify` numpy C code pattern string.

