# 16036: Functions that require support in the MathML presentation printer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16036](https://github.com/sympy/sympy/issues/16036) |
| **State** | open |
| **Labels** | `printing.mathml` |
| **Opened** | 2019-02-21 |
| **Updated** | 2019-06-23 |

## Body

The following functions/classes are currently not supported in the MathML presentation printer. Where applicable there is a LaTeX rendering of the expected output, possibly correct MathML code (note the different tags for numbers and named variables etc, which must be considered in the implementation) and maybe some more information. Note that the MathML printer will print __something__, typically the name of the function/class, but this is not the expected output.

This list will be updated.

## Functions/Classes
 - [x] Tuple: `Tuple(1, 2)`
![image](https://user-images.githubusercontent.com/8114497/53200677-6ef74e80-3622-11e9-8900-5909d9453236.png)
Currently this gives ` <mrow><mi>tuple</mi><mfenced><mn>1</mn><mn>2</mn></mfenced></mrow>` (from the general function printer) where basically the first `<mi>tuple</mi>` should be removed to get the correct rendering. **Merged**: #16065
  - [x] FiniteSet: see #15353 (no error, but to see how it should be printed) **Merged**: #16047
 - [x] set, frozenset: **Merged**: #16047
 - [x] lerchphi: see #6013, capital phi: `<mi>&#x3A6;</mi>` **Merged** #16047
 - [x] polylog: see #6013 `polylog(s,z)` should give
![image](https://user-images.githubusercontent.com/8114497/53201449-525c1600-3624-11e9-998d-f99c1de1d6d7.png)
Correct MathML code: `<msub><mi>Li</mi><mi>s</mi></msub><mfenced><mi>z</mi></mfenced>` **Merged**: #16047
 - [x] Integers: `<mi mathvariant="normal">&#x2124;</mi>` **Merged**:  #16037
 - [x] Complexes: `<mi mathvariant="normal">&#x2102;</mi>` **Merged**:  #16037
 - [x] Naturals: `<mi mathvariant="normal">&#x2115;</mi>` **Merged**:  #16037
 - [x] Reals:  `<mi mathvariant="normal">&#x211D;</mi>` **Merged**:  #16037
 - [x] Naturals0: `<msub><mi mathvariant="normal">&#x2115;</mi><mn>0</mn></msub>` **Merged**:  #16037
- [x] Union: `<mo>&#x222A;</mo>` **Merged**: #16047
- [x] Intersection: `<mo>&#x2229;</mo>` **Merged**: #16047
 - [x] Complement: `<mo>&#x2216;</mo>` **Merged**: #16047
 - [x] SymmetricDifference: `<mo>&#x2206;</mo>` **Merged**: #16047
- [x] EmptySet: `<mo>&#x2205;</mo>` **Merged**: #16037
- [x] Interval: `<mfenced open="("/"[" close=")"/"]"><mi>start</mi><mi>stop</mi></mfenced>` **Merged**: #16065
- [x] And: `<mo>&#x2227;</mo>` **Merged**: #16047
- [x] Or: `<mo>&#x2228;</mo>` **Merged**: #16047
- [x] Xor: `<mo>&#x2295;</mo>` **Merged**: #16047
- [x] Implies: `<mo>&#x21D2;</mo>` **Merged**: #16047
- [x] Equivalent: `<mo>&#x21D4;</mo>` **Merged**: #16047
- [x] Not: `<mo>&#xAC;</mo>` **Merged**: #16047
- [x] re: `<mi mathvariant="fraktur">R</mi>` **Merged**: #16065
 - [x] im: `<mi mathvariant="fraktur">I</mi>` **Merged**: #16065
 - [x] Abs, Determinant: `<mfenced open="|" close="|">...</mfenced>` **Merged**: #16065
 - [x] conjugate: `<menclose notation="top">...</menclose>` **Merged**: #16069
 - [x] factorial, factorial2: `<mo>!</mo>` `<mo>!!</mo>` **Merged**:  #16069
 - [x] binomial: `<mfenced><mfrac linethickness="0"><mn>1</mn><mn>2</mn></mfrac></mfenced>` **Merged**:  #16069
 - [x] Lambda: `<mo>&#x21A6;</mo>` **Merged**: #16139
 - [x] floor: `<mfenced open="&#x230A;" close="&#x230B;"><mi>x</mi></mfenced>` **Merged**: #16139
 - [x] ceiling: `<mfenced open="&#x2308;" close="&#x2309;"><mi>x</mi></mfenced>` **Merged**: #16139
- [x] IndexedBase: see #12089 , **Merged**: #16106 
- [x] Indexed: see #12089 , **Merged**: #16106 
- [x] tuple: see #12089 , **Merged**: #16106 
 - [x] Min: **Merged**  #16126
 - [x] Max: **Merged**  #16126
 - [x] Range:  **Merged** #16126
 - [x] exp: **Merged**  #16126
 - [x] None: **Merged**  #16126
 - [x] true/booleantrue(): **Merged**  #16126
 - [x] false/booleanfalse():  **Merged**  #16126
 - [x] -oo: **Merged**  #16126
 - [x] BaseVector, BaseScalar: **Merged** #16214 
 - [x] Dot, Curl, Divergence, Gradient, Cross: **Merged** #16214 
 - [x] AccumBound: **Merged** #16099
 - [x] gamma: **Merged** #16099
 - [x] inf, -inf: **Merged** #16099
 - [x] lowergamma: **Merged** #16099
 - [x] uppergamma: **Merged** #16099
 - [x]  zeta: **Merged** #16099
 - [x] dirichlet_eta: **Merged** #16099
 - [x] elliptic_k: **Merged** #16099
 - [x] MatrixElement: see #15974 **Merged**:  #16271
 - [x] SingularityFunction():  **Merged** : #16274
- [x] zoo: **Merged** : #16274
 - [x] NaN: **Merged** : #16274
 - [x] Transpose: **Merged** : #16274
 - [x] Adjoint: **Merged** : #16274
 - [x] ZeroMatrix: **Merged** : #16274
 - [x] Identity: **Merged** : #16274
 - [x] Inverse: **Merged** : #16274
 - [x] MatMul: **Merged** : #16274
 - [x] MatPow: **Merged** : #16274
 - [x] elliptic_f:  **Merged** #16284
 - [x] elliptic_e: **Merged** #16284
 - [x] elliptic_pi: **Merged** #16284
 - [x] Ei: **Merged** #16284
 - [x] expint: **Merged** #16284
 - [x] jacobi: **Merged** #16284
 - [x] gegenbauer: **Merged** #16284
  - [x] chebyshevt: **Merged** #16284
  - [x] chebyshevu: **Merged** #16284
  - [x] legendre: **Merged** #16284
  - [x] assoc_legendre: **Merged** #16284
 - [x] laguerre: **Merged** #16284
 - [x] assoc_laguerre: **Merged** #16284
 - [x] hermite:  **Merged** #16284
 - [x] Laplacian: **Merged** #16293
 - [x] bernoulli: **Merged** #16293
 - [x] bell: **Merged** #16293
 - [x] catalan: **Merged** #16293
 - [x] fibonacci: **Merged** #16293
 - [x] tribonacci: **Merged** #16293
- [x] HBar: **WIP** #17075
- [x] EulerGamma: **WIP** #17075
- [x] TribonacciConstant: **WIP** #17075
 - [x] Dagger: **WIP** #17075
 - [x] Contains: **WIP** #17075
- [x] HilbertSpace, ComplexSpace, FockSpace: **WIP** #17075
 - [ ] euler: **WIP** #17074
- [ ] stieltjes: **WIP** #17074
- [ ] mathieuc, mathieus, mathieucprime, mathieusprime: **WIP** #17074
- [ ] Li: **WIP** @oscargus
 - [ ] DiracDelta: **WIP** @oscargus
- [ ] Ci, Si, Chi, Shi: **WIP** @oscargus
- [ ] airyai, airybi, airyaiprime, airybiprime: **WIP** @oscargus
- [ ] TensorPowerHilbertSpace
 - [ ] ImageSet: 
 - [ ] ProductSet
  - [ ] ConditionSet: see #15353 (no error, but to see how it should be printed)
  - [ ] SeqFormula: see #12629 `SeqFormula(a, (a, 0, x))` should be 
![image](https://user-images.githubusercontent.com/8114497/53201318-fabdaa80-3623-11e9-8acc-83bb22210bc9.png)
Correct MathML code `<msubsup><mfenced open="{" close="}"><mi>a</mi></mfenced><mrow><mi>a</mi><mo>=</mo><mn>0</mn></mrow><mi>x</mi></msubsup>`
 - [ ] SeqPer, SeqAdd, SeqMul: can used `SeqFormula`
 - [ ] Cycle, Permutation
 - [ ] Product
 - [ ] Relational
- [ ] Piecewise: see #11200 and #11202 for content printer version
- [ ] MatrixSlice
 - [ ] Order:
- [ ] Commutator, AntiCommutator, Operator
 - [ ] CG, Wigner3j, Wigner6j, Wigner9j, WignerD
- [ ] QuBit, XGate, CGate, CNotGate, IdentityGate, UGate, IntQuBit
- [ ] InnerProduct, Bra, Ket, TimeDepBra, TimeDepKet, JzBra, JzKet, JzBraCoupled, JzKetCoupled, JzOp, J2Op
- [ ] Rotation
- [ ] subfactorial, RisingFactorial, FallingFactorial
- [ ] ynm, znm
- [ ] divisor_sigma, udivisor_sigma
- [ ] Mod
- [ ] meijerg, hyper, besseli, besselj, besselk, bessely, hankel1, hankel2
- [ ] jn, yn, hn1, hn2
- [ ] FourierSeries
- [ ] FormalPowerSeries
- [ ] ComplexRegion
- [ ] arrays, `[a, 2, x*y]`
- [ ] KroneckerDelta, LeviCivita
- [ ] Poly
- [ ] ComplexRootOf, RootSum
- [ ] SingleContinuousDomain, ConditionalFiniteDomain, SingleFiniteDomain, ProductContinuousDomain
- [ ] MellinTransform, InverseMellinTransform, LaplaceTransform, InverseLaplaceTransform, FourierTransform, InverseFourierTransform, CosineTransform, InverseCosineTransform, SineTransform, InverseSineTransform
- [ ] GlobalPolynomialRing
- [ ] UnevaluatedExpr
- [ ] Trace


## Resources

Presentation MathML reference: https://www.w3.org/TR/MathML2/chapter3.html

See how things render: https://www.tutorialspoint.com/online_mathml_editor.php

Latex <-> Equation editor <-> MathML: http://www.wiris.com/editor/demo/en/developers
