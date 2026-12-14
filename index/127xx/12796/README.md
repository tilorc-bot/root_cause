# 12796: Addition of Line Integration module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12796](https://github.com/sympy/sympy/issues/12796) |
| **State** | open |
| **Labels** | `diffgeom` |
| **Opened** | 2017-06-23 |
| **Updated** | 2019-03-06 |

## Body

I would like to work on adding a module which would be responsible for performing Line Integration.
I have created a rough structure of the code and would like to discuss further upon it.

```
def line_integral_3d(field , para_path , para_var, str_type, *args):
      if not type(para_path)==tuple or not len(para_path)==3: 
          raise error
      else:
          for element in para_path:
                diff_path.append(diff(element,para_var)) #diff_path has each component of para_path 
                                                                                        differentiated by para_var
          if str_type=='scalar':
              substitute values according to para_path in the field.
               expr = field*sqrt(diff_path[0]**2 + diff_path[1]**2 + diff_path[2])
               if args:
                    result = integrate(expr, (para_var, args[0], args[1]))
               else:
                     result = integrate(expr, para_var)
          else:
               if not len(field)==3:
                     Raise error
               else:
                     i=0
                     expr = S.Zero
                     while i<3:
                           expr = expr + field[i]*diff_path[i]
                            i = i+1
                     if args:
                           result = integrate(expr, (para_var, args[0], args[1]))
                     else:
                           result = integrate(expr, para_var)

          return result
```
Here

* `field:` The field (which can be scalar or vector).In case of Vector field type(field)=='tuple'.
* `para_var:` Parametric variable.
* `para_path:` Parametric Coordinates in terms of para_var (tuple of len==3).
* `str_type:` String which defines the type (i.e either 'scalar' or 'vector').
* `*args:` Represents the upper and lower bounds of para_var (if provided by the user).
