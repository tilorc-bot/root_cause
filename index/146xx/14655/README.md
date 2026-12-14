# 14655: lambdify with tensorflow: func signature for array arguments differs between numpy and tensorflow?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14655](https://github.com/sympy/sympy/issues/14655) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2018-04-23 |
| **Updated** | 2018-11-11 |

## Body

I'd like to define a function which takes a vector/array as input and computes a vector/array as output. Like a basis-function transformation. It works with numpy-lambdify, but does not seem to work with tensorflow-lambdify. The numpy-lambdified function can be called with a single vector/array-like argument, whereas the tensorflow-lambdified function complains about a missing argument, if called with a single array, and too many positional arguments, when called with two arrays.
```
# create 1-dimensional symbolic vector of length 2
x = sympy.symarray(prefix='x', shape=(2))
print(x)
### out: [x_0 x_1]

# create vector function
h = [sympy.sin(2*x[0]),
     x[0],
     x[1],
     (0.3*x[0])**2]
print (h)
### out: [sin(2*x_0), x_0, x_1, 0.09*x_0**2]

# numpy lambdify with array as argument works
func = sympy.lambdify([x], h, 'numpy')
print (func([1.0, 1.0]))
### works, out: [0.9092974268256817, 1.0, 1.0, 0.09]

# tensorflow lambdify with array as argument doesn't
tf_func = sympy.lambdify([x], h, 'tensorflow')
result = tf_func(tf.constant([1.0, 1.0]))
### --> error, out see below

sess = tf.Session()
sess.run(result) # compute result
```

error as marked above:
```
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-23-c5e27a3a3c92> in <module>()
     23 tf_func = sympy.lambdify([x], h, 'tensorflow')
---> 24 result = tf_func(tf.constant([1.0, 1.0]))
     25 print (result)
     26 sess = tf.Session()

/volume/USERSTORE/ried_sa/software/common/conda3/envs/tf/lib/python3.6/site-packages/tensorflow/__init__.py in <lambda>(_0)

TypeError: <lambda>() missing 1 required positional argument: '_Dummy_111'
```

The argspec of the lambdified functions looks as follows (which does not show a second argument to tf_func, hence calling with two arguments like `result = tf_func(tf.constant(1.0), tf.constant(1.0))` does also not work):
```
print (inspect.getfullargspec(func))
print (inspect.getfullargspec(tf_func))

FullArgSpec(args=[], varargs='argsx', varkw='kwargsx', defaults=None, kwonlyargs=[], kwonlydefaults=None, annotations={})
FullArgSpec(args=['_0'], varargs=None, varkw=None, defaults=None, kwonlyargs=[], kwonlydefaults=None, annotations={})
```

