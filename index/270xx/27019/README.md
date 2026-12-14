# 27019: Internal syntax error?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27019](https://github.com/sympy/sympy/issues/27019) |
| **State** | open |
| **Labels** | `solvers.nsolve`, `utilities.lambdify` |
| **Opened** | 2024-08-29 |
| **Updated** | 2024-12-05 |

## Body

### Description

I am sometimes getting the error shown below when using `nsolve`. I believe I discovered that this error sometimes appeared when I accidentally didn't specify all variables in the equations, but it also appears sometimes when I have. I'm not sure how to proceed. At the bottom of this post, I've included an example system that fails.

### The Error Message

```
Traceback (most recent call last):

  File [/work/bd1083/b309244/conda/envs/generation/lib/python3.11/site-packages/IPython/core/interactiveshell.py:3526](https://jupyterhub.dkrz.de/user/b309244/levante-spawner-preset/lab/tree/home/b/work/bd1083/b309244/conda/envs/generation/lib/python3.11/site-packages/IPython/core/interactiveshell.py#line=3525) in run_code
    exec(code_obj, self.user_global_ns, self.user_ns)

  Cell In[773], line 1
    G_gen = G.gen_coefficients()

  Cell In[739], line 312 in gen_coefficients
    SSSS = nsolve(s_exp, now_vars, [1 for i in now_vars])

  File [/work/bd1083/b309244/conda/envs/generation/lib/python3.11/site-packages/sympy/utilities/decorator.py:87](https://jupyterhub.dkrz.de/user/b309244/levante-spawner-preset/lab/tree/home/b/work/bd1083/b309244/conda/envs/generation/lib/python3.11/site-packages/sympy/utilities/decorator.py#line=86) in func_wrapper
    return func(*args, **kwargs)

  File [/work/bd1083/b309244/conda/envs/generation/lib/python3.11/site-packages/sympy/solvers/solvers.py:3062](https://jupyterhub.dkrz.de/user/b309244/levante-spawner-preset/lab/tree/home/b/work/bd1083/b309244/conda/envs/generation/lib/python3.11/site-packages/sympy/solvers/solvers.py#line=3061) in nsolve
    f = lambdify(fargs, f.T, modules)

  File [/work/bd1083/b309244/conda/envs/generation/lib/python3.11/site-packages/sympy/utilities/lambdify.py:903](https://jupyterhub.dkrz.de/user/b309244/levante-spawner-preset/lab/tree/home/b/work/bd1083/b309244/conda/envs/generation/lib/python3.11/site-packages/sympy/utilities/lambdify.py#line=902) in lambdify
    c = compile(funcstr, filename, 'exec')

  File <lambdifygenerated-964>:2
    return ImmutableDenseMatrix([[-mpf((0, 428620993100289, -42, 49))*_Dummy_7128 - C5**2 + mpf((0, 4947632156940333, -49, 53))*Dummy_7130 - mpf((0, 4671721187574387, -49, 53))*Dummy_7134 - mpf((0, 9437497193985, -39, 44))*Dummy_7135 + mpf((0, 5117375484170509, -48, 53))*Dummy_7136 - mpf((0, 5036625719945779, -55, 53))*R2.3(0) - mpf((0, 2178553663570659, -52, 51))*R2.3(1) + mpf((0, 440267938263879, -42, 49))], [-Dummy_7136 + mpf((0, 2022292465823655, -51, 51))*(-mpf((0, 9006118446005843, -50, 53))*Dummy_7131 + mpf((0, 4251940425986423, -49, 52))*Dummy_7132 + mpf((0, 2868537291451087, -56, 52))*R2.3(0) - mpf((0, 4511225359969637, -56, 53))*R2.3(1) + mpf((1, 1493411359893077, -50, 51)))/C5], [-Dummy_7134 + mpf((0, 2022292465823655, -51, 51))*(-mpf((0, 9006118446005843, -50, 53))*Dummy_7129 + mpf((0, 4251940425986423, -49, 52))*Dummy_7130 - mpf((0, 6867898580231335, -57, 53))*R2.3(0) - mpf((0, 4508935997360683, -55, 53))*R2.3(1) + mpf((0, 1845730916599043, -53, 51)))/C5], [-Dummy_7131 + mpf((0, 4239632243178791, -52, 52))*Dummy_7136], [-Dummy_7129 - mpf((0, 703618526854895, -51, 50))*Dummy_7130 - mpf((0, 3253409111418735, -55, 52))*Dummy_7134], [-Dummy_7132 + mpf((0, 4239632243178791, -52, 52))*Dummy_7135], [-Dummy_7130 - mpf((0, 3253409111418735, -55, 52))*Dummy_7133 - mpf((0, 703618526854895, -51, 50))*Dummy_7134], [-Dummy_7135 + mpf((0, 2022292465823655, -51, 51))*(-mpf((0, 9006118446005843, -50, 53))*Dummy_7132 + mpf((0, 4251940425986423, -49, 52))*Dummy_7136 + mpf((0, 3047137755323625, -56, 52))*R2.3(0) - mpf((0, 2396051318228311, -55, 52))*R2.3(1) + mpf((1, 8900072897221477, -118, 53)))/C5], [-Dummy_7133 + mpf((0, 2022292465823655, -51, 51))*(-mpf((0, 9006118446005843, -50, 53))*Dummy_7130 + mpf((0, 4251940425986423, -49, 52))*Dummy_7134 + mpf((0, 4584056207412407, -55, 53))*R2.3(0) + mpf((0, 7931192826279439, -54, 53))*R2.3(1) + mpf((1, 6135092984142155, -53, 53)))/C5], [-_Dummy_7128 + mpf((0, 2022292465823655, -51, 51))*(-mpf((0, 9006118446005843, -50, 53))*_Dummy_7128 - mpf((0, 6135092984142155, -53, 53))*Dummy_7134 - mpf((0, 3172787854298661, -51, 52))*Dummy_7135 + mpf((0, 4251940425986423, -49, 52)))/C5]])
                                  ^
SyntaxError: invalid syntax. Perhaps you forgot a comma?
```

### Example System
solving for `[C5, R5.3(1), R5.5(1), R2.5(1), R3.5(0), R5.2(1), R2.5(0), R3.5(1), R5.3(2), R5.2(2)]` (10 variables) in the following system of 10 expressions:
```
[-C5**2 - 0.139794446017576 * R2.3(0) - 0.483736087535527 * R2.3(1) + 18.1805698821709 * R2.5(0) - 17.1667073918525 * R2.5(1) - 8.29864388331882 * R3.5(0) + 8.78876022081757 * R5.3(1) - 97.4571305733409 * R5.5(1) + 100.105339302872

 -R2.5(0) + 0.898078263233362 * (0.039808951849561 * R2.3(0) - 0.06260582829889 * R2.3(1) + 7.5529634564234 * R5.2(1) - 7.99904004900562 * R5.2(2) - 1.32641574159205)/C5

 -R3.5(0) + 0.898078263233362 * (-0.0476556195910203 * R2.3(0) - 0.125148114020776 * R2.3(1) + 7.5529634564234 * R5.3(1) - 7.99904004900562 * R5.3(2) + 0.204917296087075)/C5

 0.941387466464059 * R2.5(0) - R5.2(2)

 -0.0903002426005588 * R3.5(0) - 0.312469395626855 * R5.3(1) - R5.3(2)

 0.941387466464059 * R2.5(1) - R5.2(1)

 -0.312469395626855 * R3.5(0) - 0.0903002426005588 * R3.5(1) - R5.3(1)

 -R2.5(1) + 0.898078263233362 * (0.0422875311895613 * R2.3(0) - 0.0665037835420132 * R2.3(1) + 7.5529634564234 * R2.5(0) - 7.99904004900562 * R5.2(1) - 2.67826826562314e-20)/C5

 -R3.5(1) + 0.898078263233362 * (0.127233118691128 * R2.3(0) + 0.440269644423865 * R2.3(1) + 7.5529634564234 * R3.5(0) - 7.99904004900562 * R5.3(1) - 0.681132148921088)/C5

 -R5.5(1) + 0.898078263233362 * (-1.40900085123737 * R2.5(1) - 0.681132148921088 * R3.5(0) - 7.99904004900562 * R5.5(1) + 7.5529634564234)/C5]
```
