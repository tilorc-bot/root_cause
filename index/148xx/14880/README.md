# 14880: Sympy has no Fourier transforms between continuous and discrete domains?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14880](https://github.com/sympy/sympy/issues/14880) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2018-07-07 |
| **Updated** | 2019-03-11 |

## Body

If there is a way in Sympy, I have not been able to find it after searching.

Mathematica has a function FourierSequenceTransform, implementing the "Discrete-Time Fourier Transform". Its mathematical definition is shown as the 3rd item in the 'Details' section here:

http://reference.wolfram.com/language/ref/FourierSequenceTransform.html

That function's inverse has various names. Mathematica calls the inverse InverseFourierSequenceTransform; Julius Smith calls it "Fourier Series" here:

https://ccrma.stanford.edu/~jos/st/Fourier_Transforms_Continuous_Discrete_Time_Frequency.html

Mathematica's implementation includes some support for generalized functions (e.g., HeavisidePi HeavisideLambda,  HeavisideTheta), but its results are not reliably accurate on expressions involving those.

Sympy omits these functions, or they are included but I have been unable to find their names?

No Z-Transform in Sympy either?
