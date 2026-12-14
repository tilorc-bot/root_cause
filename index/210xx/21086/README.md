# 21086: Add support for arrays, pointers in parse_expr for C

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21086](https://github.com/sympy/sympy/issues/21086) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2021-03-14 |
| **Updated** | 2021-03-23 |

## Body

Trying to parse C code with a various code snippets shows NotImplemented. For example:

`` SymPyExpression('''int *a = NULL''', 'c')``
``SymPyExpression('''int a[1] = {19}''', 'c')``
```
// function pointer as parameter not supported
num_integrate = 
'''double f(double x){
    return atan(x)/(x*x);
}
double trapezoidal(double f(double x), double a, double b, int n){
  double x,h,sum=0,integral;
  int i;
  h=fabs(b-a)/n;
  for(i=1;i<n;i++){
    x=a+i*h;
    sum=sum+f(x);
  }
  integral=(h/2)*(f(a)+f(b)+2*sum);  
return integral;'''

SymPyExpression(num_integrate, 'c')`
```
Would be useful to extend support to such C constructs.


