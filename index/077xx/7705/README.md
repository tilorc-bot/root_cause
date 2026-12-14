# 7705: trigsimp is slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7705](https://github.com/sympy/sympy/issues/7705) |
| **State** | open |
| **Labels** | `Performance`, `simplify` |
| **Opened** | 2014-07-07 |
| **Updated** | 2019-04-07 |

## Body

``` py
from sympy import S, trigsimp

M = S("""Matrix([[d_L*g*m_L*sin(theta1(t)) +
d_T*g*m_T*((-sin(theta2(t))*sin(theta3(t)) +
cos(theta2(t))*cos(theta3(t)))*sin(theta1(t)) + (sin(theta2(t))*cos(theta3(t))
+ sin(theta3(t))*cos(theta2(t)))*cos(theta1(t))) -
d_T*l_L*m_T*(-sin(theta2(t))*cos(theta3(t)) -
sin(theta3(t))*cos(theta2(t)))*(omega1(t) + omega2(t) + omega3(t))**2 -
d_T*l_L*m_T*(sin(theta2(t))*cos(theta3(t)) +
sin(theta3(t))*cos(theta2(t)))*omega1(t)**2 - d_T*l_U*m_T*(omega1(t) +
omega2(t))**2*sin(theta3(t)) + d_T*l_U*m_T*(omega1(t) + omega2(t) +
omega3(t))**2*sin(theta3(t)) + d_U*g*m_U*(sin(theta1(t))*cos(theta2(t)) +
sin(theta2(t))*cos(theta1(t))) + d_U*l_L*m_U*(omega1(t) +
omega2(t))**2*sin(theta2(t)) - d_U*l_L*m_U*omega1(t)**2*sin(theta2(t)) +
g*l_L*m_T*sin(theta1(t)) + g*l_L*m_U*sin(theta1(t)) +
g*l_U*m_T*(sin(theta1(t))*cos(theta2(t)) + sin(theta2(t))*cos(theta1(t))) +
l_L*l_U*m_T*(omega1(t) + omega2(t))**2*sin(theta2(t)) -
l_L*l_U*m_T*omega1(t)**2*sin(theta2(t)) - (I_Tz + m_T*(d_T**2 +
d_T*l_L*(-sin(theta2(t))*sin(theta3(t)) + cos(theta2(t))*cos(theta3(t))) +
d_T*l_U*cos(theta3(t))))*Derivative(omega3(t), t) - (I_Tz + I_Uz + m_T*(d_T**2
+ d_T*l_L*(-sin(theta2(t))*sin(theta3(t)) + cos(theta2(t))*cos(theta3(t))) +
2*d_T*l_U*cos(theta3(t)) + l_L*l_U*cos(theta2(t)) + l_U**2) + m_U*(d_U**2 +
d_U*l_L*cos(theta2(t))))*Derivative(omega2(t), t) - (I_Lz + I_Tz + I_Uz +
d_L**2*m_L + m_T*(d_T**2 + 2*d_T*l_L*(-sin(theta2(t))*sin(theta3(t)) +
cos(theta2(t))*cos(theta3(t))) + 2*d_T*l_U*cos(theta3(t)) + l_L**2 +
2*l_L*l_U*cos(theta2(t)) + l_U**2) + m_U*(d_U**2 + 2*d_U*l_L*cos(theta2(t)) +
l_L**2))*Derivative(omega1(t), t) + T_a(t)],
[d_T*g*m_T*((-sin(theta2(t))*sin(theta3(t)) +
cos(theta2(t))*cos(theta3(t)))*sin(theta1(t)) + (sin(theta2(t))*cos(theta3(t))
+ sin(theta3(t))*cos(theta2(t)))*cos(theta1(t))) -
d_T*l_L*m_T*(sin(theta2(t))*cos(theta3(t)) +
sin(theta3(t))*cos(theta2(t)))*omega1(t)**2 - d_T*l_U*m_T*(omega1(t) +
omega2(t))**2*sin(theta3(t)) + d_T*l_U*m_T*(omega1(t) + omega2(t) +
omega3(t))**2*sin(theta3(t)) + d_U*g*m_U*(sin(theta1(t))*cos(theta2(t)) +
sin(theta2(t))*cos(theta1(t))) - d_U*l_L*m_U*omega1(t)**2*sin(theta2(t)) +
g*l_U*m_T*(sin(theta1(t))*cos(theta2(t)) + sin(theta2(t))*cos(theta1(t))) -
l_L*l_U*m_T*omega1(t)**2*sin(theta2(t)) - (I_Tz + m_T*(d_T**2 +
d_T*l_U*cos(theta3(t))))*Derivative(omega3(t), t) - (I_Tz + I_Uz + d_U**2*m_U
+ m_T*(d_T**2 + 2*d_T*l_U*cos(theta3(t)) + l_U**2))*Derivative(omega2(t), t) -
(I_Tz + I_Uz + m_T*(d_T**2 + d_T*l_L*(-sin(theta2(t))*sin(theta3(t)) +
cos(theta2(t))*cos(theta3(t))) + 2*d_T*l_U*cos(theta3(t)) +
l_L*l_U*cos(theta2(t)) + l_U**2) + m_U*(d_U**2 +
d_U*l_L*cos(theta2(t))))*Derivative(omega1(t), t) + T_k(t)],
[d_T*g*m_T*((-sin(theta2(t))*sin(theta3(t)) +
cos(theta2(t))*cos(theta3(t)))*sin(theta1(t)) + (sin(theta2(t))*cos(theta3(t))
+ sin(theta3(t))*cos(theta2(t)))*cos(theta1(t))) -
d_T*l_L*m_T*(sin(theta2(t))*cos(theta3(t)) +
sin(theta3(t))*cos(theta2(t)))*omega1(t)**2 - d_T*l_U*m_T*(omega1(t) +
omega2(t))**2*sin(theta3(t)) - (I_Tz + d_T**2*m_T)*Derivative(omega3(t), t) -
(I_Tz + m_T*(d_T**2 + d_T*l_U*cos(theta3(t))))*Derivative(omega2(t), t) -
(I_Tz + m_T*(d_T**2 + d_T*l_L*(-sin(theta2(t))*sin(theta3(t)) +
cos(theta2(t))*cos(theta3(t))) +
d_T*l_U*cos(theta3(t))))*Derivative(omega1(t), t) + T_h(t)]])""")

trigsimp(M)
```

This takes about a minute to complete. But the expressions are not that large. I think a lot of time is spent calling factor on something. 

