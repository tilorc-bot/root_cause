# 30844: Printers: systematic review of precedence and other defects across LaTeX, pretty, str/srepr, MathML and code printers (~230 findings)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30844](https://github.com/sympy/sympy/issues/30844) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2026-10-25 |
| **Updated** | 2026-11-14 |

## Body

> **AI disclosure.** This issue text and the underlying review were produced by an AI agent (Claude Code, models Claude Opus 5.5 and Claude Fable 5.1) at the request of the account owner. Every finding below was executed on master `bfb177ed52` (2026-10-25); reviewer findings were re-run by an independent verification pass. Items whose target language had no compiler available here (Fortran, Rust, Octave, R, Maple, Mathematica, GLSL, torch) are marked **(R)**: the printer output was executed, the language semantics were checked against that language's documentation.

This is a systematic review of all printers for **wrong precedence** (missing parentheses that change the meaning of the printed expression) plus other defects (wrong output, invalid output, crashes on valid input, ignored settings). It is one umbrella issue so the findings can be triaged together; individual items can be split out as needed. Items marked **tested-buggy** have an existing test asserting the wrong output.

Method: code reading of every `_print_*`/`_latex`/`_pretty`/`_sympystr` method, ~5000 hand-built constructs (mostly `evaluate=False` / `UnevaluatedExpr` trees), random-tree fuzzers that evaluate the printed output numerically (Python/mpmath/NumPy via `eval`, C via gcc, JS via node, Julia 1.12) or round-trip it (`parse_expr` for str, `eval` for srepr, pdflatex for LaTeX validity).

Setup used in the reproducers:
```python
from sympy import *
x, y, z, n, k, i, j, a, b, s, t = symbols('x y z n k i j a b s t'); f, g = symbols('f g', cls=Function)
A, B = MatrixSymbol('A', 2, 2), MatrixSymbol('B', 2, 2)
P = lambda b, e: Pow(b, e, evaluate=False); M = lambda *a: Mul(*a, evaluate=False)
```


### 1. `precedence_traditional` never reaches `precedence_Mul` 
(`printing/precedence.py:145,181-183`): `PRECEDENCE_TRADITIONAL = PRECEDENCE.copy()` contains the key `"Mul"`, so the class-name lookup returns 50 for every `Mul` and never calls `precedence_Mul`, which returns Add (40) for negative Muls. `precedence_traditional(-x) == 50` but `precedence(-x) == 40`. Every LaTeX/pretty `parenthesize(..., PRECEDENCE['Mul'], strict=True)` misses negative Muls: `latex(Mod(-x,y)) == latex(-Mod(x,y)) == '- x \bmod y'`; `latex(Quaternion(x,-y,z,w))` gives `x + - y i + ...`.
### 2. `CodePrinter._print_Mul` re-evaluates denominators*; **fixed in #31103**
(`codeprinter.py:576`, `b.append(Pow(item.base, -item.exp))`): `Pow(Pow(y,-1),1)` evaluates back to `Pow(y,-1)`, which has Pow precedence but prints as `1/y`, so no parentheses are added. `M(x, P(P(y,-1),-1))` (= `parse_expr('x/(1/y)', evaluate=False)`) prints `x/1/y` in pycode, `x/1.0/y` in C/R/GLSL, `x ./ 1 ./ y` in Julia, `x./1./y` in Octave, `x/1d0/y` in Fortran, `x/1/y` in JS/Maple — wrong value in every CodePrinter subclass (Rust and Mathematica are fine). Executed in Python, C, JS, Julia.  
### 3. Relational lhs/rhs are never parenthesized in LaTeX 
(`latex.py:1721`), pretty (`pretty.py:223-229`) and most code printers (`c.py:392`, `jscode.py:129`, `julia.py:191`, `octave.py:209`, `rcode.py:238`, `rust.py:446`, `mathematica.py:166`, `glsl.py:296`, `fortran.py:376`): `ccode(Eq(x, Eq(y,z), evaluate=False))` gives `x == y == z`; `julia_code(Eq(x>1, y>1, evaluate=False))` gives `x > 1 == y > 1`, a chained comparison (executed: wrong value). See #11366.
### 4. `_print_Not` tests `arg.is_Boolean`*, which is False for `Relational` and `Contains` 
(`latex.py:1154`, `pretty.py:241`): `latex(Not(x>y, evaluate=False))` gives `\neg x > y`; `latex(Not(Contains(x, Interval(0,1))))` gives `\neg x \in \left[0, 1\right]`.
### 5. Pretty printer returns composite pictures with ATOM binding
(inline `p/q` Rationals, negative Floats, Union/`_print_seq`, MatAdd, Dot, TensorProduct, inline `sin²(x)`), so `prettyForm.__pow__`/`__mul__` add no parentheses: `pprint(P(Rational(2,3), x))` prints `2/3` with superscript `x` (reads 2/3ˣ); `Rational(-1,2)**n + x` prints `-1/2ⁿ + x`. Shows up in `fps(sin(x))`.
### 6. The Limit direction marker is glued to the printed point
(`latex.py:922`, `pretty.py:680-688`): `latex(Limit(f(x),x,a+b))` gives `\lim_{x \to a + b^+}`; `Limit(f(x),x,a**2)` gives `a^{2}^+` (TeX double-superscript error).
## LaTeX printer (`printing/latex.py` and external `_latex` methods)

<details><summary>Crashes / invalid TeX (every TeX claim confirmed with pdflatex)</summary>

- `latex(LaplaceTransform(f(t),t,s)**2)` → `TypeError: _print_LaplaceTransform() got an unexpected keyword argument 'exp'`. Same for all Mellin/Fourier/Sine/Cosine transforms and inverses, `Pow(Piecewise(...),2,evaluate=False)`, `Lambda(x,x**2)**2`, and any Function subclass with `_latex(self, printer)` (e.g. the biomechanics curves, user Functions). `latex.py:686,714` pass `exp=` for every `is_Function` base.
- `latex(Feedback(Series(t1,t2), t3))` prints a Python tuple in the denominator (`\left( \frac{1}{1}, \ ...\right)`): stray comma at `latex.py:2769`, `den_term_2 = tf, Series(...)`.
- Double superscripts (TeX error): `Limit(f(x),x,a**2)` → `a^{2}^+`; `Operator('A^a')**2` → `A^{a}^{2}` (`parenthesize_super` only for `is_Symbol` bases, `latex.py:726`); `adjoint(Symbol('A^a', commutative=False))` → `A^{a}^{\dagger}` (`complexes.py:1023-1028`); `RaisingOp('a')**2` → `a^{\dagger}^{2}`; `Die('D^6',6)**2` → `D^{6}^{2}`; `HadamardPower(MatrixSymbol('A^b',2,2),2)` → `A^{b}^{\circ {2}}` (`latex.py:1903`); `udivisor_sigma(n)**2` → `\sigma^*^{2}\left(n\right)` (`latex.py:3004`; **tested-buggy** `test_latex.py:789,791`); `units.degree**2` → `^\circ^{2}`; `UnevaluatedExpr(exp(z))**2` → `e^{z}^{2}` (the `is_Function` branch is skipped and `precedence_traditional` unwraps UnevaluatedExpr to Func precedence).
- `AntiSymmetricTensor('v_1',(i,),(j,))` → `{v_1^{i}_{j}}` (double subscript; `secondquant.py:218`).
- `latex(Array(list(range(24)),(2,12)))` → `\begin{array}{cc}` with 12 columns ("Extra alignment tab"): `latex.py:1970` uses `shape[0]` instead of `shape[-1]`. This is the fix for #26652 and fails on that issue's own reproducer `Array(ones(2,11))`.
- `latex(Array([]))`, `Array([],(0,2))`, `Array([],(2,0))` → `IndexError` (`latex.py:2001`); pretty crashes too (`pretty.py:1301`).
- `latex(Permutation(list(range(1,12))+[0]), perm_cyclic=False)` → `pmatrix` with 12 columns (amsmath max 10; `latex.py:465`).
- Units: `Quantity._latex` wraps the abbreviation in `\text{}` unescaped: `latex(josephson_constant)` → `\text{K_j}` ("Missing $ inserted"); same for `von_klitzing_constant`, `coulomb_constant`, `planck_energy_density`, `vacuum_permittivity`, `avogadro_number`, `magnetic_constant`, any `Quantity('foo_bar')` (`units/quantities.py:113-117`, `unit_definitions.py:293,296,312,373`). `latex(hbar)` → `\text{hbar}` (stylistic).
- diffgeom names in `\text{}` unescaped/untranslated: `Patch('P_1', M)` → `\text{P_1}_{\text{M}}`; `Manifold('alpha',2)` → `\text{\alpha}` (`latex.py:2926,2935,2938`). `CoordSys3D('C_1').x` → `\boldsymbol{x}_{\textbf{C_1}}` (`latex.py:2951`).
- `latex_escape` emits `\textbackslash`/`\textasciitilde`/`\textasciicircum` without a terminating `{}`: `latex('a\\b')` → `\mathtt{\text{a\textbackslashb}}` ("Undefined control sequence"; `latex.py:135,138,139`).
- Symbol/function names with TeX-special characters leak raw: `Symbol('a%b')+1` → `a%b + 1` (comment), likewise `#`, `&`, `$`, `{`; `latex(Function('a%b')(x))` crashes with `ValueError: unsupported format character` (`latex.py:1036`). `_print_Symbol`/`_hprint_Function` never call `latex_escape`.
- `disable_split_super_sub=True`: `Symbol('x^2')` → `x\^2` (text accent in math mode); `Function('f_1')(x)` → `\operatorname{f\}_1{\left(x \right)}` (unbalanced brace; `latex.py:954-957,1698`). The setting is missing from the `latex()` docstring.
- Undefined functions named like LaTeX commands: `Function('frac')(x)` → `\frac{\left(x \right)}` ("Missing }"); `Function('root')(x)` → `\root{...}` (`latex.py:941-942`).
- `TableForm([[1,2]], headings=[['r_1'],['c_1','c_2']]).as_latex()` puts headings in text mode (`r_1 & $1$`; `tableform.py:318-333`); `headings=[None,['c&1','c%2']]` inserts `&`/`%` raw (`tableform.py:330-345`).
- `latex(Poly(x**2+1,x).rep)` → `AttributeError: 'DMP_Python' object has no attribute 'ring'` (`latex.py:2685`; pretty has the same at `pretty.py:2762`).
- Custom `mul_symbol` is concatenated without spaces: `latex(2*x, mul_symbol=r'\star')` → `2\starx`; free-group elements likewise (`latex.py:200-213,2615-2621`).
</details>

<details><summary>Wrong precedence / wrong value</summary>

- Root cause 1: `Mod(-x,y)` and `-Mod(x,y)` both print `- x \bmod y`; `Mod(x,-y)` → `x \bmod - y`; `Mod(-x,y)*z` → `z \left(- x \bmod y\right)`. Also `_print_Mul` (`latex.py:596-598`) emits `"- " + convert(Mod)` without `_needs_mul_brackets`.
- `Mod(x, Mod(y,z))` and `Mod(Mod(x,y), z)` both print `x \bmod y \bmod z` (`latex.py:1883-1888`).
- Relationals (root cause 3): `Eq(Eq(x,y), False)` → `x = y = \text{False}`; `Eq(x, Eq(y,z), evaluate=False)` → `x = y = z`; `Eq(And(p,q), Or(p,q))` → `p \wedge q = p \vee q`.
- `Not` (root cause 4): `\neg x > y`, `\neg x \in \left[0, 1\right]`.
- `Subs(f(x),x,1)**2` → `\left. f{\left(x \right)} \right|_{\substack{ x=1 }}^{2}` (reads as evaluation between limits; Subs has Atom precedence).
- `Derivative(f(x),x)*Derivative(g(x),x)` → `\frac{d}{d x} f{\left(x \right)} \frac{d}{d x} g{\left(x \right)}` (reads as d/dx[f·g']); same for `Limit*Limit`, `Mul(Derivative, 2)`, `Mul(Limit, 2)`: `_needs_mul_brackets` (`latex.py:344-346`) covers only Integral/Product/Sum. See #18349.
- Limit point (root cause 6): `\lim_{x \to a + b^+}`, `- a^+`.
- `Sum(Mod(n,3),(n,0,10))` → `\sum_{n=0}^{10} n \bmod 3` (reads (Σn) mod 3); same for Product, Limit, Derivative, Integral (`latex.py:753,772,925` check only Add/AssocOp).
- `adjoint(Integral(A,x))` → `\int A\, dx^{\dagger}`; `adjoint(Derivative(F(x),x))` likewise (`complexes.py:1025`).
- `tensor.functions.TensorProduct(A+B, C)` → `A + B \otimes C`; diffgeom `TensorProduct`/`WedgeProduct` the same (`latex.py:2116-2122`); quantum `A*TensorProduct(A,B)` → `A {A}\otimes {B}` (TensorProduct has Mul precedence in `precedence.py:151`).
- `InnerProduct(Bra('a'),Ket('b'))**2` → `\left\langle a \right. {\left|b\right\rangle }^{2}` (squares only the ket); `OuterProduct(...)**2` likewise.
- `Pow(Float('2.5e20'),2,evaluate=False)` → `{2.5 \cdot 10^{20}}^{2}` (braces only; renders as stacked scripts). **Tested-buggy** `test_latex.py:2555`. See #21159.
- `x*AlgebraicNumber(sqrt(2),[1,2])` → `x \sqrt{2} + 2`; `Pow(AlgebraicNumber(...),2)` → `\sqrt{2} + 2^{2}`: `_print_AlgebraicNumber` (`latex.py:651-655`) prints `as_expr()` while the object is an Atom.
- `M(2, M(-y, z))` → `2 - y z`; `M(x, M(-y,z))` → `x - y z` (`_needs_mul_brackets` relies on `could_extract_minus_sign()`, which only checks `args[0].is_Number`, `latex.py:333-335`).
- `MatMul(A, -x, B)` → `A - x B`; `MatMul(A, -x)` → `A - x` (`latex.py:1847`); `MatMul(2, 3, A)` → `2 3 A` (no `\cdot`, `latex.py:1856-1858`).
- `Operator(x+y)**2` → `x + y^{2}`; `Dagger(Operator(x+y))` → `x + y^{\dagger}` (`qexpr.py:313`; Operator is Atom).
- `ConditionSet(x, Or(x>1,x<0), S.Reals)` → `x \in \mathbb{R} \wedge x > 1 \vee x < 0` (`latex.py:2442-2446`).
- `divisor_sigma(n, k+1)` → `\sigma_k + 1\left(n\right)`; `divisor_sigma(n, 10)` → `\sigma_10` (`latex.py:2989,2999`; `udivisor_sigma` same).
- `ArrayElement(ArrayAdd(A1,B1),(i,))` → `{{A + B}_{i}}` (`latex.py:2088` passes `True` as positional `is_neg` instead of `strict=True`).
- physics.vector `_latex` parenthesizes only `Add` coefficients: `UnevaluatedExpr(x+y)*N.x` → `x + y\mathbf{\hat{n}_x}`; `Mod(x,2)*N.x`, `Integral(x,x)*N.x` likewise (`vector.py:244-245`, `dyadic.py:188-190`). str has the same (`vector.py:318`, `dyadic.py:271`).
- Ring/field elements over QQ with Python ground types (no gmpy2): `field('x,y',QQ); latex(fx/(fy-1))` → `\frac{x}{y - \mathtt{\text{-1}}}`; `ring('x',QQ); latex(qx - QQ(1,2))` → `x - \mathtt{\text{-1/2}}` (no `_print_` handler for `PythonMPQ`, so `rings.py:2485-2487` never strips the sign).
- `fold_func_brackets=True`: `latex(f(x))` → `fx`; `f(2*x)` → `f2 x`; `\operatorname{asinh}x`; `\cos {- x}` (`latex.py:1029`).
- `Differential(R2_r.x)**2` → `\operatorname{d}x^{2}`.
</details>

<details><summary>Settings ignored / wrong helper / lower severity</summary>

- `decimal_separator='comma'`: the element separator is not switched to `;` outside tuple/list/set, so `Interval(1.5,2.5)` → `\left[1{,}5, 2{,}5\right]`, `f(1.5,2.5)` → `f{\left(1{,}5,2{,}5 \right)}`, `Max(x,1.5)` likewise (ambiguous).
- `fold_short_frac`/`fold_frac_powers` ignored on the Rational-base path: `P(Rational(1,2),Rational(-2,3))` → `\frac{1}{(\frac{1}{2})^{2/3}}` (plain `(`, slash exponent; `latex.py:695-701`).
- `adjoint_style` ignored by the `adjoint` function and hence `Dagger(Operator)` (`complexes.py:1023-1028`); only matrix `Adjoint` honours it.
- `DiagramGrid` ignores every setting (`latex.py:2853` calls module-level `latex()`).
- `str()` instead of `self._print`: `DFT(Symbol('alpha'))` → `\text{DFT}_{alpha}` (`latex.py:2808`); `TransferFunctionMatrix` of `DiscreteTransferFunction` prints raw `{0.100000000000000}`/`T_s` (`latex.py:2803-2804`).
- `inv_trig_style` ignored for function classes: `latex(asin, inv_trig_style='full')` → `\operatorname{asin}`, so `A.applyfunc(asin)` is affected (`latex.py:1063-1067`).
- `mat_symbol_style='plain'` prints `OneMatrix`/`ZeroMatrix` as bare `1`/`0`: `MatMul(A, OneMatrix(2,2))` → `A 1`.
- `ArrayAdd(A1,-B1)` → `A + -1 \boxtimes B` (no sign handling, `latex.py:2137`).
- `_hprint_Function` splits trailing digits/underscores of built-in names: `atan2(y,x)` → `\operatorname{atan}_{2}`, `erf2`, `jacobi_symbol` → `\operatorname{jacobi}_{symbol}`, codegen `exp2`/`expm1`.
- `PurePoly(x**2+1,x)` → `\operatorname{PurePoly}{\left( _0^{2} + 1, _0, ...\right)}` (empty-base scripts).
- Monospace fallbacks: `domain=\mathtt{\text{QQ<sqrt(2)>}}`, `\mathtt{\text{ZZ\_I}}`, ring elements over GF/RR/EX/algebraic fields, HolonomicFunction, DomainMatrix, PowerBasis; raw class names `SetExpr\left(...\right)`, `Operator\left(A,B\right)`, `QFT_{0,2}`, `CartanType('A2')` → `\text{TypeA}` (rank lost).
- Redundant parentheses: `MatPow(Identity(2),2)` → `\left(\mathbb{I}\right)^{2}`; sympy.vector `x*C.i` → `\left(x\right)\mathbf{\hat{i}_{C}}`; `TensMul` `x\frac{1}{y}A{}^{i}`.
- `MatrixSymbol('A^b',2,2)[0:1,0:1]` → `A^{b}\left[:1, :1\right]` (`latex.py:1800`); `exp_polar(x)` → `e^{x}` (acknowledged TODO); unevaluated `Mul(x, 3)` → `x 3`, `Mul(sin(2), 3)` → `\sin{\left(2 \right)} 3`.
</details>

## Pretty printer (`printing/pretty/`)

<details><summary>Picture reads as a different expression</summary>

- `pretty(MatAdd(B,(1-x)*A), order='none')` → `B (1 - x)⋅A` (the `+` is dropped; `pretty.py:907-913` assumes a "negative" term starts with `-`). Related **tested-buggy** spacing `"-A*B -B*C + A*B*C"` in `test_MatrixSymbol_printing`.
- A Sum/Product/Limit that is not the last factor of a Mul captures the following factors: `Product(k,(k,1,n))*Sum(1/k,(k,1,n))` puts the Sum inside the Product body; `Sum(1/k,(k,1,n))*Limit(sin(k*x)/x,x,0)` likewise (`pretty.py:2057-2126`, bindings at 555/664/691, `stringpict.py:452/459`). Evaluated expressions.
- Root cause 5: `P(Rational(2,3),x)`, `Rational(-1,2)**n + x`, `Float(-2.5)**n` lose parentheses on the base (`pretty.py:2212-2218,88-94`).
- `Mod(x, y+z)` → `x mod y + z`; `Mod(x, Mod(y,z))` → `x mod y mod z` (`pretty.py:1978`). See #23912.
- `Complement(X, Complement(Y,Z))` prints identically to `(X\Y)\Z` (`pretty.py:2313-2319`); `ProductSet(Complement(X,Y),Z)` → `X \ Y × Z`; `SymmetricDifference(Union(X,Y),Z)` → `X ∪ Y ∆ Z`; `ProductSet(U,U)` with `U=Union(X,Y)` → `X ∪ Y²` (`pretty.py:2229-2235,2294-2311`).
- `HadamardPower(A+B,2)` → `A + B` with `∘2`; `DotProduct(v+w,u)` → `v + w⋅u`; `HadamardProduct(KroneckerProduct(A,B),D)` → `A ⨂ B∘D` (`pretty.py:980,1006`); `Transpose(BlockMatrix([[A+B]]))` → `A + B` with `T`.
- Relationals/logic (root causes 3, 4): `Not(t<x)` → `¬t < x`; `Not(Contains(...))` → `¬x ∈ ...`; `Eq(Eq(x,y),Eq(y,z))` → `x = y = y = z`; `Eq(And(p,q), r)` → `p ∧ q = r`.
- `Dot(N.i,N.j)**2` → `(i_N)⋅(j_N)²` (exponent on the second factor only; `pretty.py:126-136`).
- `(ComplexSpace(2)+FockSpace())**3` → `C² ⊕ F` with `⨂3` (`hilbert.py:642-649`); str gives `C(2)+F**3`.
- Quantum `TensorProduct(A,C)*B` → `A⨂ C⋅B`; `TensorProduct(Ket(x), Operator('A'))` → `❘x⟩A` (`tensorproduct.py:208-221`).
- `P(sin(x)**2, 3)` → `sin²(x)` with a stray `3` above (`stringpict.py:504-508`).
- `Limit(x,x,y+z)` → `x─→y + z⁺` (root cause 6); `Limit(1/x,x,oo)` → the denominator collides with the subscript: `x─→∞x` (`pretty.py:688-691`).
- sympy.vector pictures have baseline 0: `pretty(Eq(C.i/x + C.j, C.j))` puts `= j_C` on the top row next to the numerator, reading `1 = j_C`; same for `Dot`, `Cross`, `Curl`, `Divergence`, containers (`pretty.py:1272`, 96-152).
- `MatrixElement` with numeric indices concatenates the digits: `A[1,23]` and `A[12,3]` both print `A₁₂₃` (`pretty.py:827-828`); `A[i,j]**2` prints `(A)²[i, j]` (`pretty.py:834-841`).
- `Product(k+1,(k,1,n)) + 1` → `∏ k + 1 + 1` (no Add parens, unlike Sum; `pretty.py:504-506`).
- `Derivative(f(x),(x,n**2))` shows `d**n**2`/`dx**n**2` (`str()` at `pretty.py:350,364`).
- physics.control `Parallel` puts `+` on the wrong row when a fraction bar is not at `height//2` (`pretty.py:1063,1077`).
</details>

<details><summary>Crashes, settings, lost information</summary>

- `pretty(Range(0, m))` with symbolic `m` → `ValueError: Invalid method for symbolic Range` (`pretty.py:2258`, `len(s)`); `pretty(Array([]))` → `IndexError` (`pretty.py:1301`).
- `pretty(SigmaX())` → `False`; `SigmaX()+1` → `1 + False`; `SigmaX('1')*SigmaY('2')` → `1⋅2` (`pauli.py` has no `_print_contents_pretty`, so `qexpr.py:284-285` prints the label `(False,)`).
- `pretty([N.x|N.y])` / `pretty((N.x|N.y, 1))` → `AttributeError: 'Fake' object has no attribute 'height'` (`dyadic.py:206-250`). Duplicate of #28989.
- `pretty(Poly(x**2+1,x).rep)` → `AttributeError: 'DMP_Python' object has no attribute 'ring'` (`pretty.py:2762`).
- Non-ASCII in ASCII mode: `pretty(30*degree, use_unicode=False)` → `30°` (**tested-buggy** `test_degree_printing`); `Dagger(BosonOp('a'))`, `FermionOp`, `RaisingOp` print `†` (`boson.py:113`, `fermion.py:111`, `sho1d.py:159`); `Density(...)` prints `ρ`; `Gradient`/`Laplacian`/diffgeom print `∇`/`∆`/`∂` (`pretty.py:96-151,2888`).
- `pretty(SingularityFunction(x, a/b, n), use_unicode=False)` is garbled (`<  a     - - + x   b    >`; `pretty.py:1835` iterates a prettyForm's lines).
- `mat_symbol_style='bold'` ignored for Greek-named MatrixSymbols (`pretty_symbology.py:133-134` builds `greek_bold_unicode` with the plain lambdas; `GB` at line 126 has a typo). **Tested-buggy** `test_matrixSymbolBold` asserts `'ω'`. Also not applied to `MatrixElement`.
- Function names mangled into sub/superscripts: `reduced_totient(n)` → `reducedₜₒₜᵢₑₙₜ(n)`; `divisor_sigma` → `divisor_σ` (`pretty.py:1665`).
- Information loss: `Symbol('x_') + x` → `x + x`; `L2(Interval(0,1))` → `L²`; `FunctionMatrix` looks like a 1×1 matrix; `exp_polar(x)` prints like `exp(x)`; `KroneckerDelta(i,j,(0,n))` drops the range; `Mul(x,-1,2,evaluate=False)` → `x⋅-2` (`stringpict.py:465-470`).
- `prettyForm.LINE` (a string) is used as a binding at `pretty.py:993,1676`.
</details>

## str / srepr / python() / MathML / dot / TableForm

<details><summary>StrPrinter</summary>

- `sstr(M(-1, x, P(Rational(2,3), -1)))` → `-x/2/3` (= -x/6; `str.py:271` computes `prec` before the sign is stripped). Positive coefficient prints `x/(2/3)` correctly.
- Noncommutative factors reordered in unevaluated Muls: `str(Mul(B**-1, A, 2, evaluate=False))` → `A*2/B` (`str.py:281-283` has no `is_commutative` check).
- `str(Float(0.1, precision=4))` → `0.e-1` (`str.py:754`, `dps = 0 if prec < 5`).
- `str(O(1, x))` → `O(1)` (`str.py:421-424`).
- `_print_Interval` ignores `sympy_integers`/`full_prec`/`min`/`max` (`str.py:215` uses `str.format`).
- `str(Function('Rational')(x) + 1)` → `AttributeError: 'Rational' object has no attribute 'p'` (also `Function('Integer')`, `Function('Float')`, user `class Rational(Function)`): `precedence()` dispatches on class name through the MRO with no AppliedUndef guard (`precedence.py:135-141`). Affects str, python(), pycode, ccode.
- `str(Variable(x, type=real, attrs=[dimension(10)]))` → `TypeError: _print_Integer() got an unexpected keyword argument 'joiner'` (`codegen/ast.py:1398-1403`).
- `sstr(TableForm)` / `sstr(Vector)` (classes) → TypeError (`printer.py:320-322`).
- PolyElement constant term sign: `ring('v', ZZ.frac_field(t)); str(v + K.from_sympy((1-t)/t))` → `v - (-t + 1)/t`; over `QQ<sqrt(2)>` → `s - ANP(...)`; over EX → `x - EX(-y - 1)` (`rings.py:2487-2489` strips `-` only if the string starts with it). Elements over GF print `3 mod 5*x**2`.
- **Tested-buggy**: `str(Xor(y,x))` → `y ^ x` (sympifies to Pow; `test_str.py:1058`); `Identity`/`ZeroMatrix`/`OneMatrix` → `I`/`0`/`1` (`test_str.py:1207-1209`).
- `str(TableForm(...))` ignores `formats` and settings (`tableform.py:261`); `wipe_zeros` misses `Float(0)` (`tableform.py:262,348`); `alignments=['l','r']` crashes (`tableform.py:170`).
- `str(Mul(Pow(y,-x), 2, evaluate=False))` → `2/y**(1*x)` (`str.py:289-291`); `str(Object('a"b'))` unescaped; `RootSystem('A2')` → `RootSystem()` (data not in `args`).
</details>

<details><summary>srepr</summary>

- QQ coefficients come back as floats: `ring('x', QQ); srepr(X/2)` → `...[((1,), 1/2)]`; `DMP_Python([1/2, 1], QQ)`; `DomainMatrix([[1/2]], (1, 1), QQ)` (no `mpq` handler).
- `srepr(Poly(x**2+1, x, modulus=5))` drops domain/modulus/extension (no `_print_Poly`). See #19644.
- Not evaluable: `Str` is not exported from `sympy` (`eval(srepr(MatrixSymbol('X',2,2)))` → `NameError: Str`; `test_repr.py:33` injects it); `ExprCondPair` (every Piecewise), `AccumulationBounds`, `MatrixElement`, `CartesianComplexRegion`/`PolarComplexRegion`, `PolyRing`/`PolyElement`/`FracField`, `GlobalPolynomialRing`, `SingleContinuousPSpace` (every stats RandomSymbol), `Class`; `QQ<sqrt(2)>`, `ZZ[x]`, `3 mod 5`, `Q.custom`.
- Lossy: `Wild('w', exclude=[x])` → `Wild('w')`; `Function('f', real=True)` and `nargs` dropped (see #15938); `AlgebraicNumber` alias; `RealField(prec=100)` → `RR`; `GroebnerBasis` drops `domain`/`order`; `Quaternion(..., real_field=False)` drops the flags; `MutableDenseNDimArray([1,2])` → `[1, 2]`; `BlockMatrix` embeds blocks in an `ImmutableDenseMatrix` and eval raises; `srepr(ZZ_I(1,2))` → `1 + 2*I` (an Add).
- physics.vector/sympy.vector/units: `srepr(ReferenceFrame('N'))` → `N`; `srepr(N.x + 2*N.y)` → `Vector((ImmutableDenseMatrix(...), N))` (eval raises); `srepr(C.x)` → `C.x`; `srepr(Quantity('foo', abbrev='fo'))` → `foo` (a user quantity named like a built-in evaluates to the built-in).
- `srepr(QQ.old_frac_field(x))` → `AttributeError: 'FractionField' object has no attribute 'field'` (`repr.py:307-310`).
</details>

<details><summary>python()</summary>

- `python(Symbol('if') + Rational(1,3))` → `e = if_ + 1/3` (float): with renamings it falls back to `str()` (`python.py:86-87`).
- `python(Symbol('x_{1}') + 2*Symbol('x_1'))` declares `x_1` twice and gives `e = 3*x_1` (`python.py:56`).
- `python(Limit(f(x),x,0))` emits `+ = Symbol('+')` (Limit stores `dir` as `Symbol('+')`; `python.py:33-37`).
- `python(f(x) + Symbol('f'))` declares `f` as Symbol and Function (`python.py:53-83`); `python(x + Wild('w'))` never declares `w_`; `python(Function('sin')(x))` → `e = sin(x)` (the builtin; `python.py:28`).
- Assumptions and `commutative=False` dropped; `Dummy` prints as undefined `_x`; `MatrixSymbol` never declared; names not validated (`a'b = Symbol('a'b')`); symbols named `Symbol`/`Function` shadow the constructors.
</details>

<details><summary>MathML (content and presentation)</summary>

- **Wrong value, presentation**: `parse_expr('-(a+b)', evaluate=False)` → `<mo>-</mo><mrow>a + b</mrow>` (−a+b); `a - (b - c)` → a−b−c; `x**(-(y+z))` → x^{−y+z} (`mathml.py:736,751`). 23/600 fuzzed trees; zero after adding the parentheses.
- **Wrong value, content**: `parse_expr('x**2 + y + y', evaluate=False)` → `<plus/>x² y y y` (`mathml.py:204,209` use `arg == args[-1]`, a value comparison).
- `Mul(-2, 3, evaluate=False)` (presentation) → `<mo>-</mo><mn>6</mn><mo>mn</mo><mn>1</mn>` (`mathml.py:716,721`); content gives `times 6 1`.
- `A*B*A` (noncommutative, `mul_symbol='dot'`) drops the operator between A and B (`mathml.py:726`, `term == terms[-1]`).
- Invalid XML: `mathml(x < y, printer='presentation')` → `<mo><</mo>` (**tested-buggy** `test_mathml.py:1438,1446`); symbol names not escaped (`a<b`, `a&b`); `ZeroMatrix`/`OneMatrix` → `<mn>&#x1D7D8</mn>` without `;` (**tested-buggy** `test_mathml.py:2010-2011`); content `_print_Symbol` emits `mml:msub` without declaring the prefix (`mathml.py:393,404`).
- Content: `F(x)` and `f(x)` both → `<apply><f/>`, `Function("f'")` → malformed (`mathml.py:153,467`; **tested-buggy** `test_mathml.py:755`); `re`/`im` → `<re/>`/`<im/>`; `Ci(x)` → `<apply><ci/>...` (`ci` is the identifier element); one `<bvar>` for several derivative variables (`mathml.py:454-461`); `Rational(1,2)` as `<divide/>` (**tested** `test_mathml.py:236`); `<transpose>`, `<inverse>`, `<matpow>`, `<unevaluatedexpr>`, `<determinant>`, `<equivalent>`, `<ite>`, `<product>`, `<mod/>` (should be `<rem/>`), `<interval>` with `<false/>` children — from the `_print_Basic` fallback.
- Presentation: `Derivative(f(x),(x,2))` renders d²/(d² x) instead of d²/dx² (`mathml.py:1154-1167`); `Eq(And(p,q), r)` → `p∧q=r`; no handlers for UnevaluatedExpr, Mod, Piecewise, Product, Order, Subs, Quantity; `Heaviside(x)` shows its implicit second argument in both printers.
- Crashes: `mathml(Derivative(f(x),(x,n)))` → `TypeError: cannot determine truth value of Relational` (`mathml.py:1156,458`); `mathml(Range(x,y), printer='presentation')` → ValueError (`mathml.py:1486-1500`); `mathml(1.5)`, `mathml('abc')`, `mathml({x:1})` → `AttributeError: 'str' object has no attribute 'toxml'` (`mathml.py:66-71`); `mathml(True, printer='presentation')` → `<mi>mn</mi>`; content `Piecewise((x, x>0))` → ValueError (`mathml.py:219`).
- Both printers drop the Limit direction (`mathml.py:267,815`). Settings `inv_trig_style`, `symbol_names`, `fold_func_brackets`, `long_frac_ratio` are declared but never read.
</details>

<details><summary>dot / tree</summary>

- `dotprint(Symbol("x'"))` and `dotprint(Symbol('a"b'))` emit unescaped quotes in node ids/labels (graphviz syntax error; `dot.py:138,164`).
- `dotprint(Matrix([[1]]))`, `tree(Matrix([[1]]))`, `dotprint([x,1])`, `dotprint(5)` → `AttributeError: ... no attribute 'args'` (`dot.py:159`).
</details>

## Code printers

<details><summary>Shared (`codeprinter.py`, `precedence.py`)</summary>

- Root cause 2 (`x/(1/y)` → `x/1/y`) and root cause 3 (relationals) above.
- `strict=True` does not block StrPrinter fallbacks: `ccode(Sum(x,(x,1,n)), strict=True)` → `Sum(x, (x, 1, n))`; `ccode(A.T)` → `A.T`; `ccode(A.I)` → `A**(-1)`; `jscode(I*x)` → `I*x`; also Lambda, Subs, Poly, FiniteSet, Dict, Permutation, Quaternion, MatrixSlice, ElementwiseApplyFunction, OneMatrix — in every subclass (`codeprinter.py:613-634` blacklists `_print_Basic` plus a fixed list, but StrPrinter's concrete methods win in the MRO).
- Unevaluated integer ratios become integer division: `ccode(M(2, P(3,-1)))` → `2/3` (= 0); same in GLSL and Fortran (`codeprinter.py:595`). Evaluated Rationals are fine since #4428.
- `fcode(Equivalent(a,b,c))` → `a .eqv. b .eqv. c` (left-assoc; wrong for F,F,F; `codeprinter.py:530-535`) **(R)**.
- Piecewise rewrite meets ITE inside And/Or: `pycode(ITE(And(ITE(x<0,y<0,z<0), x<1), y<1, z<1))` → `TypeError: expecting bool or Boolean, not Piecewise(...)` (`pycode.py:262-264` deep rewrite; C uses `deep=False`); also every printer using `expr.rewrite(Piecewise)` for Min/Max (`codeprinter.py:454-458`). Related: #27647.
- `Xor`/`Implies`/`ITE` containing an unevaluated `Not` of a relational with a non-atomic operand (`Not(x+1<0, evaluate=False)`) crash in `Not.to_nnf` (`boolalg.py:982`, reached from `codeprinter.py:541-542`); for `ITE` only printers without `_print_ITE`.
- Unnamed `Dummy` prints as `_Dummy_34` (invalid Fortran identifier, reserved in C; `codeprinter.py:348-352`).
</details>

<details><summary>Python family (pycode / mpmath / NumPy / SciPy / lambdify) — executed</summary>

- mpmath `log2` unparenthesized: `lambdify(x, log2(x)**2, 'mpmath')(8)` → 4.33 (expected 9); code `log(x)/log(2)**2` (`pycode.py:887-889`).
- SciPy `lowergamma`/`uppergamma`/`betainc`/`betainc_regularized` unparenthesized: `lambdify((a,x), lowergamma(a,x)**2, 'scipy')(3.0,1.5)` → 0.073 (expected 0.146; code `gamma(a)*gammainc(a, x)**2`); `2*betainc_regularized(a,b,x,y)` → `2*betainc(a,b,y) - betainc(a,b,x)` (`numpy.py:389-416`). The mapping was added for #16536.
- `lambdify(x, x+2.5, 'cmath')` → `RecursionError` (`pycode.py:765-766`, `CmathPrinter._print_Float` calls `self._print(e)` on the Float; from the fix for #24828).
- `zoo` → `KeyError: 'ComplexInfinity'` in Mpmath/NumPy/SciPy printers (`pycode.py:76-78,202-203`); PythonCodePrinter prints `math.nan`.
- `pycode(re(x))`/`im(x)` → `PrintMethodNotImplementedError` (NumPy has `numpy.real`); appears whenever `sign`/`Abs` is rewritten.
- `pycode(Eq(Not(x), Not(y)))` → `(not x == not y)` (SyntaxError; `pycode.py:246-259`).
- `SymPyPrinter` prints `Not(x)` as `notx` (`pycode.py:92`); loses exactness: emits `(1/2)*x`, `3.1415926535897932`, `(x > 0) and (y > 0)`, `(x == y)`, so `lambdify(..., 'sympy')` returns `0.5*x`, raises on Piecewise/And, returns `False` for `Eq`. See #25360.
- `lambdify(x, Matrix([x,2]), 'math')` → `NameError: ImmutableDenseMatrix` (`pycode.py:291-294`). Regression of #4033.
- `NumExprPrinter`: `lambdify(..., 'numexpr')` emits `and`/`or` for And/Or (numexpr rejects them; `lambdarepr.py:29-40`); `_print_CodeBlock` passes `self` twice (`lambdarepr.py:222-226`).
- `pycode(Symbol('await')+1)` → `await + 1` (`async`/`await` missing from reserved words, `pycode.py:15-20`).
- SciPy `subfactorial(k)` → `gammaincc(k + 1, -1)` = NaN; NumPy `factorial` → `math.factorial` (fails on floats/arrays; #6520); SciPy sparse matrix entries stringified with `str()` (`numpy.py:367-379`, `NameError: exp`); `NumPyPrinter._print_Contains` ignores `fully_qualified_modules` and `module_imports` (`numpy.py:79-83`).
- Floats printed with 15 significant digits (`lambdify(x, Float(1)/3*x)(1.0) != 1/3`); JS/Octave/R/Fortran/Julia/Rust too, C uses 17. See #16464.
</details>

<details><summary>C / C++ — executed with gcc/g++</summary>

- `ccode(Abs(floor(x)))` → `abs(floor(x))` (integer `abs` on a double: implicit declaration, truncation; `c.py:40` uses `is_integer`).
- `ccode(Mod(x,y))` → `fmod(x, y)` (wrong sign for negative operands; **tested-buggy** `test_c.py:160`); `ccode(Mod(i**2, j))` → `((pow(i, 2) % j) + j) % j` (`%` on double, compile error; **tested-buggy** `test_c.py:158`); `ccode(Mod(x,y), standard='c89')` and `cxxcode(..., standard='c++98')` → `AttributeError: no attribute '_print_math_func'` (`c.py:303`).
- `cxxcode(Min(x, 2))` → `std::min(2, x)` (no match for `min(int, double)`; **tested-buggy** `test_cxx.py:13-14`). See #20557.
- `ccode(For(i, Range(10,0,-1), [...]))` → `for (i = 10; i < 0; i += -1)` (never iterates); `Range(0, n**2)` → `i < n**2` (`c.py:398-407` uses `str()`).
- `ccode(Print([x]))` → `printf(%s\n, x)` (unquoted default format; `c.py:566-576`).
- `ccode(A[i**2, j])` → `A[i**2*n + j]`; `A[Symbol('float'),0]` → `A[float*n]` (`c.py:381-383`; same pattern in `jscode.py:190`, `rcode.py:227`, `rust.py`, `julia.py:357`, `octave.py`).
- `cxxcode(Declaration(Variable(x, type=bool_)))` → `(bool, None) x` (`cxx.py:147`, `c.py:481-484`); `'catch,'` typo in the C++98 reserved words (`cxx.py:19`).
- `ccode(2**70*x)` → an int literal that overflows (gcc warns and prints 0); `M_PI`/`M_E` undefined under `-std=c99`.
</details>

<details><summary>Fortran (R; no gfortran)</summary>

- **Regression from #30514 (31e03dc7ed):** `fcode(2*Piecewise((x,x>1),(y,True)), standard=95, source_format='free')` → `AttributeError: 'ExprCondPair' object has no attribute 'evalf'` (the new `parenthesize` override at `fortran.py:304` runs `N()` over every Function's arguments; it also turns `2*Mod(i,3)` into `2*(      modulo(1.0d0*i, 3.0d0))`).
- `fcode(aug_assign(x,'*',y+z))` → `x = x * y + z` (`fortran.py:387`).
- `fcode(sign(r), standard=95)` with `r` real → `merge(cmplx(0d0, 0d0), r/abs(r), ...)` (`fortran.py:202`; `is_complex` is checked before realness). See #12267.
- Type mismatches: `merge(x, 0, ...)`, `max(0, x)` (Integer 0); `2**(-2)`/`i**(-2)` integer exponentiation → 0; `Eq(x>1,y>1)` → `x > 1 == y > 1` (needs `.eqv.`).
- `For(i, Range(10,0,-1), ...)` → `do i = 10, -1, -1` (overshoots; `fortran.py:430-440` uses `stop - 1` regardless of sign).
- `Declaration(Variable(x, type=intc))` with `standard=2003` → `ValueError: too many values to unpack` (`fortran.py:447` iterates a dict).
- `Print([x], '(F10.3)')` → `write(*, fmt=""(F10.3)"", ...)` (`fortran.py:676-686`).
- Mod output carries a hard-coded indent (`fortran.py:328`); `floor`/`ceiling` marked unsupported; `_print_Stream` maps stdout to `input_unit` from `iso_c_binding` (dead code; `fortran.py:664-675`).
</details>

<details><summary>JavaScript — executed with node</summary>

- No reserved words at all: `jscode(Symbol('var') + Symbol('new'))` → `new + var` (`jscode.py:46`).
- `jscode(S.true)` → `True` (ReferenceError); no `_print_BooleanTrue/False`.
</details>

<details><summary>Julia — executed with Julia 1.12</summary>

- `julia_code(atan2(y,x))` → `atan2(y, x)` (undefined; Julia uses `atan(y, x)`; `julia.py:28`).
- `julia_code(E*x)` → `e * x` (undefined); `eulergamma`, `catalan`, `golden` likewise (**tested-buggy** `test_julia.py:104,132-139`).
- `julia_code(Identity(3))` → `eye(3)` (removed in Julia 1.0; **tested-buggy** `test_julia.py:201,208`); `HadamardPower(A,2)` → `A.**2` (ParseError; `julia.py:394-399`); `Matrix([[x**2]])` → `[x**2]` (`julia.py:331-335`); `A[i**2,0]` → `A[i**2 + 1,1]`.
- No reserved words (`end`, `function`; `julia.py:48`); `factorial(x)` emitted for non-integer args (MethodError; `julia.py:24`).
- Max/Min are rewritten to Piecewise (no `max`/`min` mapping): with `real=True` symbols Abs is expanded too and `Max(x, sqrt(Abs(y)-1))` evaluates `sqrt(-y - 1)` before its guard (DomainError at x=1, y=3), and `Dummy` symbols from the core rewrite leak into the code (`_Dummy_48`).
</details>

<details><summary>Rust (R; no rustc)</summary>

- Method call binds tighter than unary minus: `rust_code(P(Float(-2.5),2))` → `-2.5_f64.powi(2)` (= −6.25); `(-2)**x` → `-2.0_f64.powf(x)`; `UnevaluatedExpr(x-y)**2` → `x - y.powi(2)` (`rust.py:339` parenthesizes only when `len(args) > 1`).
- `as` casts not parenthesized (with `i, j` integer): `rust_code(Eq(x, i+j))` → `x == i + j as f64`; with `x` also real, `rust_code(x*(i+j))` → `x*i + j as f64` (`rust.py:421`). Same bug as #28418 (reopened; fix in #30867), still present for a cast of an Add.
- Crashes: `rust_code(Rational(1,2)**x)`, `sin(S.Half)` → `TypeError: _print_Rational() got an unexpected keyword argument '_type'` (`rust.py:441`); `sqrt(i)`, `i**x`, anything with `UnevaluatedExpr` → `cannot create mpf` (`rust.py:417,574`).
- Invalid literals/types: `x.ln()/2_i32.ln()`, `1_i32.atan2(x)`, `2/x` (int / f64), `i.powi(2)` (i32 has no `powi`), `Max(2,x)` → `{2} else {x}` (mismatched arm types). See #26967, #27275.
- `rust_code(Dummy('x') + Symbol('x'))` → `x + x` (`rust.py:471-472`); `codegen(..., 'Rust')`/`RustCodePrinter().doprint` bypass the `rust_code` rewrites (`// unsupported: Mod`, `max(x, y)`; see #26993); floats with 15 digits (**tested-buggy** `test_rust.py:369`).
</details>

<details><summary>Octave / R / Maple / Mathematica / GLSL / TensorFlow / PyTorch (R)</summary>

- Octave: `legendre(n, x)` returns all P_n^m, not P_n(x) (`octave.py:33`; **tested-buggy** `test_octave.py:71`); Piecewise masking `c.*a + ~c.*b` gives NaN when the inactive branch is Inf (`Piecewise((1/x, x>0), (oo, True))`; see #15012).
- R: `rcode(A[0,1])` → `A[1]` and `rcode(Matrix([x,y,z]), assign_to=B)` → `B[0] = x; ...` (0-based; **tested-buggy** `test_rcode.py:415,473`); comments use `//` (`rcode.py:111`); `aug_assign` → `x += y + z;` (invalid R; **tested-buggy** `test_rcode.py:456`); `For(i, Range(10,0,-1))` → `seq(from=10, to=-1, by=-1)`, `Range(0,0)` → `seq(from=0, to=-1, by=1)` (R error); `erf` mapped to `erf`, which base R lacks.
- Maple: `sign` should be `signum`, `gamma` should be `GAMMA` (Maple's `gamma(k)` is a Stieltjes constant), `atan2` → `arctan(y,x)`, `loggamma` → `lnGAMMA`, `polygamma` → `Psi`; `maple_code(Derivative(f(x,y),x,y))` → `ValueError: too many values to unpack` (`maple.py:249-257`); `maple_code(TribonacciConstant + x)` → KeyError (`maple.py:178-179`).
- Mathematica: `mathematica_code(Heaviside(x))` → TypeError (lambda takes one arg; `mathematica.py:118`); `DiracDelta(x, 1)` same (`:117`); `elliptic_f` → `EllipticE` (wrong function; `mathematica.py:92`); `Float('1e-20')*x` → `1.0e-20*x` (Wolfram parses as `1.0*e - 20`; no `_print_Float`); `floor`/`ceiling`/`sign`/`frac` print lowercase names (undefined); Piecewise unsupported; `UnevaluatedExpr(x)*UnevaluatedExpr(y)` → `1*x**y` (NonCommutativeMultiply).
- GLSL: `glsl_code(x**2)` → `pow(x, 2.0)` (undefined for x<0 per spec); `sinh` etc. marked unsupported.
- TensorFlow/PyTorch: `MatPow(A,-1)` → RecursionError, `MatPow(A,n)` → TypeError (`[base]*exp`; `tensorflow.py:198-200`, `pytorch.py:221-222`); torch `Transpose` of a square matrix → `torch.transpose(A).t()` (needs `dim0, dim1`; `pytorch.py:124-131`); `torch.special.gamma` does not exist (**tested-buggy** `test_torch.py:542,548`); `torch.log(2)`/`torch.sqrt(3)` on Python numbers raise; `torch_code(expr, **settings)` forwards settings to `doprint` (TypeError for every setting; `pytorch.py:296-298`).
</details>

## Relation to existing issues

- Already reported (open): #11366 (nested relationals in code printers), #23912 (pretty Mod parenthesization), #18349 (Derivative product), #28989 (Dyadic in a Tuple), #26967 / #27275 / #26993 (Rust), #27647 / #24961 (Piecewise/ITE rewrite TypeError), #19644 (srepr Poly), #15938 (srepr Function assumptions), #16464 (lambdify precision), #25360 (lambdify 'sympy'), #6520 (factorial), #12267 (Fortran sign), #15012 (Octave Piecewise NaN), #16882 (C fractions), #21159 (LaTeX Float power), #23736 (julia_code umbrella), #5520 (python()), #25271 (MathML validity).
- Closed but not fixed / regressed: #26652 (Array column spec — the fix uses the wrong axis), #4033 (lambdify Matrix with 'math' — regression), #28418 (Rust `as` cast parentheses — still wrong for a cast of an Add, e.g. `Eq(x, i+j)`; fix in #30867), #4428 (C integer division — still present for unevaluated `Mul(2, Pow(3,-1))`), #8175 (LaTeX Limit direction — now printed, but attached to the last term of the point), #11375 (pretty Mod — rhs still unparenthesized), #16536 (SciPy lowergamma — mapping added without parentheses), #24828 (cmath printer — Float recursion).
- Looks fixed and could be closed: #17909 (LaTeX Complement with Union now parenthesizes).


