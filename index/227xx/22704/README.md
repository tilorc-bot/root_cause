# 22704: Funny substitution bug

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22704](https://github.com/sympy/sympy/issues/22704) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-12-18 |
| **Updated** | 2022-01-03 |

## Body

This is my `srepr` expression:

`"ArrayDerivative(Mul(Symbol('Lambda_0', real=True), Sum(Mul(Pow(pi, Integer(-1)), Pow(Add(Pow(Symbol('x_0_tau', real=True), Integer(2)), Pow(Symbol('y_0_tau', real=True), Integer(2))), Integer(-1)), Pow(besselj(Integer(1), Mul(Integer(2), pi, Pow(Add(Pow(Symbol('x_0_tau', real=True), Integer(2)), Pow(Symbol('y_0_tau', real=True), Integer(2))), Rational(1, 2)))), Integer(2))), Tuple(Symbol('n', integer=True), Integer(1), Symbol('m', integer=True)))), Tuple(MatrixSymbol(Str('theta'), Integer(3), Integer(1)), Integer(1)))"`

Which looks like this:

![image](https://user-images.githubusercontent.com/15238739/146652205-47171771-9794-4914-a301-bdbc99124dab.png)

Substituting theta + x_0_tau + y_t_tau with anything that the outer derivative contains means sympy doesn't substitute both values:

e.g. (The variable that subs leaves out is seemingly alphabetical? And if you do a sequential subs it'll be the last sub that gets left out)
`integrand.subs({theta_lhs:r,x_0_tau:r,y_0_tau:r})`

Bad:

![image](https://user-images.githubusercontent.com/15238739/146652300-45cc74d7-26f3-49bf-80ab-52e8a8635ca4.png)

`integrand.subs({theta_lhs:r,x_0_tau:r})`

FIne:

![image](https://user-images.githubusercontent.com/15238739/146652319-dd3bd882-6f59-48a6-b0d4-39f6e815f7d7.png)

`integrand.subs({theta_lhs:r,y_0_tau:r})`

Fine:

![image](https://user-images.githubusercontent.com/15238739/146652329-69cd0f91-5cb4-4e5a-b0eb-a4aac21222cd.png)

integrand.subs({x_0_tau:r,y_0_tau:r})

Fine:

![image](https://user-images.githubusercontent.com/15238739/146652346-daf4eccc-0f2c-4130-be36-c1ce33e9fc2a.png)

Any advice on whether this is a bug or me being stupid is very welcome,

Thanks

Craig

P.s. if you run a simplify afterwards it'll sometimes do the substitution correctly but it'll also try and solve the Bessel function and the Sum which never computes


