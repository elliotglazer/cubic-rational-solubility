# Mixed variation of the two scalar secondary entries

This gives the precise remaining quadratic term in the small
ordered-$\alpha$ graph of [C14/opposite.md](../C14/opposite.md)
§4. For that graph use the positive summand of
[reverse.md](reverse.md) and **two more** good equal decrements,
so that $d_E=-1,d_B=0$. The desired first spaces are
$$
 A_E=\langle\alpha,\beta\rangle,\quad
 B_E=\langle\tau,y,z\rangle,\quad
 A_P=\langle t_f,t_g\rangle,\quad B_P=\langle t_e,G_\alpha\rangle.
$$
When $\alpha$ is a genuine ordered point, the odd primary entry
on $y,z$ is zero, and the scalar secondary entries on
$(\beta,y),(\beta,z)$ are respectively zero and nonzero, the
finite-group argument there makes $y$ genuine. The additive scalar
ambiguity on its second letter then reduces to the genuine $\alpha$
and the free $f\beta$ correction. This is conditional on the local
and global gauge prescriptions. The calculation below does not
assert the secondary prescriptions.

## 1. Scalar variation with fixed first letters

Compute on the positive field, using $d f(g,h)=f(g)+f(h)-f(gh)$
for trivial coefficients and the usual inhomogeneous cup. Use the
required signs for descent. In a sum over the positive field one
divides by two. Let $x$ be an additive scalar first letter and
$u$ an odd one, in particular $x=\beta$ and $u=y$ or $z$. Take
four scalar actions with first digits
$$
                 \tau_{ij}=\tau+i a+j b,\qquad i,j\in\{0,1\}.
$$
Here $a,b$ are odd cubic characters, and the actions are related
by the corresponding cubic twists. With $\lambda^2=-3$, normalize
the twisting unit of digit $t$ to have second digit $t^2/2$.
The mixed difference of the second action digits is the pointwise
product $ab$, since the second digit of the reference action is
unchanged. For a quantity $F$ write
$\Delta F=F_{11}-F_{10}-F_{01}+F_{00}$.

Suppose the second letters are taken coherently as
$$
         X_{ij}=X+iV_a+jV_b,\qquad
         U_{ij}=U+iW_a+jW_b
$$
with
$$
         dV_c=-c\cup x,\qquad dW_c=-c\cup u,\qquad c=a,b.
$$
Assume the two-letter rows so specified are actual Selmer rows
at each of the four scalars. This is an additional hypothesis on
the four local conditions. Choose global third cochains $R_{ij}$
completing the additive row to an absolute cocycle, and $S_{ij}$
likewise for the odd row. Use also actual local continuations
$R_{ij,v}, S_{ij,v}$ of the same cochain representatives. All
these choices are through the third letter only. In particular,
the absolute completions need not be Selmer.

The mixed third equations are
$$
\begin{split}
 d\Delta R&=-a\cup V_b-b\cup V_a-(ab)\cup x,\\
 d\Delta S&=-a\cup W_b-b\cup W_a-(ab)\cup u.                  \tag{1}
\end{split}
$$
Indeed the first component carries into the third one, but it is
the same at all four vertices. The second component has no such
carry at this precision since $3\lambda=-\lambda^3$. The mixed
difference of the first digit acting on the second letter gives
the two cross terms, and that of the second digit acting on the
first gives the last term. These formulas are valid also for the
local continuations.

In the convention pairing the odd tester first the mixed
secondary variation is
$$
       \sum_v\operatorname{inv}_v
                \big(u\cup(\Delta R-\Delta R_v)\big).           \tag{2}
$$
Each expression inside the invariant is closed. A different
global absolute lift changes (2) by zero by reciprocity.
When the two first slots are both primary radical, the secondary
entries do not depend on a change of their Selmer second letters
by global first classes. This does not imply that an arbitrary
four-tuple of second Selmer letters can be chosen in the affine
form used above.

## 2. Exchange and its limitation

Put $L_c=W_c-cu$, so $dL_c=u\cup c$. Define
$$
\begin{split}
 M&=\Delta S-aW_b-bW_a+abu,\\
 B&=L_a\cup b+L_b\cup a-u\cup(ab).
\end{split}
$$
Pointwise products here have one argument. Then
$$
 dM=B,\qquad
 d\big(L_a\cup V_b+L_b\cup V_a-M\cup x\big)
                         =d(u\cup\Delta R).                    \tag{3}
$$
For the first identity expand
$d(aW_b)=-a\cup W_b-W_b\cup a-(ab)\cup u-b\cup(au)$
and the symmetric formula, and use the six mixed terms of
$d(abu)$. For the second use $dL_c=u\cup c$ and $dV_c=-c\cup x$.
Thus the difference in (3) is a global closed cochain. Subtract
the corresponding local closed cochains and use reciprocity to
obtain
$$
 \sum_v\operatorname{inv}_v
                \big(u\cup(\Delta R-\Delta R_v)\big)
       =-\sum_v\operatorname{inv}_v
                \big((\Delta S-\Delta S_v)\cup x\big).         \tag{4}
$$
For the local subtraction the two terms with the $V$'s cancel
literally. This uses the same second-letter representatives in
the global and local calculations. In applying reciprocity to a
global two-cochain it is the **closed difference** in (3) that
may be summed.

In particular swapping the two slots exchanges the problem with
the other third digit. To see what remains even for a single
changing twist, put $b=a$ and $V_b=V_a$ in (1). The mixed
equation is now $d\Delta R=a\cup V_a-a^2\cup x$. Its right side
still contains a primitive $V_a$ chosen for this same new $a$.
An old primitive with differential independent of the new twist
is not supplied by (3). For a mixed difference with one twist
fixed in advance the other primitive can be removed by a further
comparison. The diagonal specialization cannot use that observation
as an advance prescription of the new Frobenius readings. This is
a limitation of the stated exchange, not an impossibility theorem
for other methods of controlling the two secondary entries.

## 3. A restriction on using a free choice of $y$

Suppose one attempts to prescribe just the nonzero $(\beta,z)$
entry, replacing $y$ by $y+c z$ after seeing the other entry.
Assume the same scalar $\alpha$ and its same ordered second letter
$Y$ are used, and the lower threefold comparison has middle
$\lambda\beta$ and plane $-g\alpha+\lambda(fy-gY)$. Comparing
local two-letter solutions for $c=0$ and $c=1$ forces
$(0,fz)$ to be locally first Kummer everywhere on the opposite
side. Indeed the difference is zero at first level and can be
divided once as a local Kummer after matching the common first
representative. The first-letter ambiguity from such division
is itself a Kummer. As $z$ is global this gives a row of $A_P$.
It is independent of $t_f,t_g$ in the displayed graph, since
the middle of $t_f$ is $-\alpha$, and $t_g$ has only $g$ plane.
Thus the smaller graph does not allow this shortcut with fixed
ordered lower data. This conclusion need not apply to a different
graph or when an additional independent change of $Y$ is available.
