# 28215: test-suite fails on a clean checkout

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28215](https://github.com/sympy/sympy/issues/28215) |
| **State** | open |
| **Labels** | `physics.biomechanics` |
| **Opened** | 2025-07-07 |
| **Updated** | 2026-10-09 |

## Body

I checkout out https://github.com/sympy/sympy/releases/tag/1.14.0 and ran `./setup.py test` as suggested in `README.md`, and got the following failures:
```
**********************************************************************
File "/tmp/sympy/doc/src/explanation/modules/physics/biomechanics/biomechanics.rst", line 803, in biomechanics.rst
Failed example:
    fl_M_act3.doit()
Expected:
    0.1*exp(-3.98991349867535*(-1 + l_M(t)/l_M_opt)**2) + 0.433*exp(-12.5*(-0.717 + l_M(t)/l_M_opt)**2/(-0.1495 + l_M(t)/l_M_opt)**2) + 0.814*exp(-21.4067977442463*(-1 + 0.943396226415094*l_M(t)/l_M_opt)**2/(1 + 0.390740740740741*l_M(t)/l_M_opt)**2)
Got:
    0.1*exp(-(-2.82485875706215 + 2.82485875706215*l_M(t)/l_M_opt)**2/2) + 0.433*exp(-(-0.717 + l_M(t)/l_M_opt)**2/(2*(-0.0299 + 0.2*l_M(t)/l_M_opt)**2)) + 0.814*exp(-(-1.06 + l_M(t)/l_M_opt)**2/(2*(0.162 + 0.0633*l_M(t)/l_M_opt)**2))
**********************************************************************
File "/tmp/sympy/doc/src/explanation/modules/physics/biomechanics/biomechanics.rst", line 900, in biomechanics.rst
Failed example:
    fv_M3.doit()
Expected:
    0.886 - 0.318*log(8.149*sqrt((-0.0458952018652595 - v_M(t)/v_M_max)**2 + 0.0150588346410601) - 0.374 - 8.149*v_M(t)/v_M_max)
Got:
    0.886 - 0.318*log(sqrt((-0.374 - 8.149*v_M(t)/v_M_max)**2 + 1) - 0.374 - 8.149*v_M(t)/v_M_max)
**********************************************************************
File "/tmp/sympy/doc/src/explanation/modules/physics/mechanics/autolev_parser.rst", line 82, in autolev_parser.rst
Failed example:
    sympy_code = parse_autolev(open('double_pendulum.al'), include_numeric=True)
Exception raised:
    Traceback (most recent call last):
      File "/Users/jason/.pyenv/versions/3.11.11/lib/python3.11/doctest.py", line 1355, in __run
        exec(compile(example.source, filename, "single",
      File "<doctest autolev_parser.rst[1]>", line 1, in <module>
        sympy_code = parse_autolev(open('double_pendulum.al'), include_numeric=True)
                                   ^^^^^^^^^^^^^^^^^^^^^^^^^^
    FileNotFoundError: [Errno 2] No such file or directory: 'double_pendulum.al'
**********************************************************************
File "/tmp/sympy/doc/src/explanation/modules/physics/mechanics/autolev_parser.rst", line 87, in autolev_parser.rst
Failed example:
    print(sympy_code)
Exception raised:
    Traceback (most recent call last):
      File "/Users/jason/.pyenv/versions/3.11.11/lib/python3.11/doctest.py", line 1355, in __run
        exec(compile(example.source, filename, "single",
      File "<doctest autolev_parser.rst[2]>", line 1, in <module>
        print(sympy_code)
              ^^^^^^^^^^
    NameError: name 'sympy_code' is not defined
**********************************************************************
**********************************************************************
File "/tmp/sympy/doc/src/tutorials/physics/biomechanics/biomechanical-model-example.rst", line 725, in biomechanical-model-example.rst
Failed example:
    np.rad2deg(q_vals)
Expected:
    [ 5.         -0.60986636  9.44918589 88.68812842]
Got:
    [  5. -10.   0.  75.]
**********************************************************************
File "/tmp/sympy/doc/src/tutorials/physics/biomechanics/biomechanical-model-example.rst", line 770, in biomechanical-model-example.rst
Failed example:
    eval_diffeq(q_vals, u_vals, a_vals, e_vals, p_vals)
Expected:
    ([[ 0.00333333 -0.15174161 -0.00109772 -0.00152436]
     [ 0.19923894  0.31       -0.04923615  0.00996712]
     [ 0.01743115  0.          0.29585191  0.0011276 ]
     [ 0.         -0.29256885 -0.0005241  -0.29983226]], [[-0.9121071]
     [ 0.       ]
     [-0.       ]
     [ 0.       ]], [[0.]
     [0.]])
Got:
    ([[ 0.00333333 -0.15912778 -0.00939647 -0.01842699]
     [ 0.19923894  0.4222278  -0.          0.12678548]
     [ 0.01743115  0.          0.28977775  0.        ]
     [ 0.         -0.21979788 -0.         -0.27189234]], [[-1.3407308]
     [ 0.       ]
     [-0.       ]
     [ 0.       ]], [[0.]
     [0.]])
```
```
Traceback (most recent call last):
  File "/tmp/sympy/./setup.py", line 309, in <module>
    setup(name='sympy',
  File "/tmp/.venv/lib/python3.11/site-packages/setuptools/__init__.py", line 115, in setup
    return distutils.core.setup(**attrs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/.venv/lib/python3.11/site-packages/setuptools/_distutils/core.py", line 186, in setup
    return run_commands(dist)
           ^^^^^^^^^^^^^^^^^^
  File "/tmp/.venv/lib/python3.11/site-packages/setuptools/_distutils/core.py", line 202, in run_commands
    dist.run_commands()
  File "/tmp/.venv/lib/python3.11/site-packages/setuptools/_distutils/dist.py", line 1002, in run_commands
    self.run_command(cmd)
  File "/tmp/.venv/lib/python3.11/site-packages/setuptools/dist.py", line 1102, in run_command
    super().run_command(command)
  File "/tmp/.venv/lib/python3.11/site-packages/setuptools/_distutils/dist.py", line 1021, in run_command
    cmd_obj.run()
  File "/tmp/sympy/./setup.py", line 175, in run
    runtests.run_all_tests()
  File "/tmp/sympy/sympy/testing/runtests.py", line 329, in run_all_tests
    from all import run_examples  # type: ignore
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'all'
```
