# The local row test outside three

Use the notation of C21/moving.tex, §§2–4 and 9. Let $p\ne3$.
Over **every finite extension** of $\mathbf Q_p$, at every smooth
member of the moving family, local primary Kummer membership of $w$
implies local primary Kummer membership of $\rho$. This is an
unconditional limitation on the quadratic-field shortcut.

We may pass to the field containing both signs, by restriction and
corestriction of degree prime to three. We may omit a finite number
of smooth parameters by local constancy. Write $v$ for the
normalized valuation of this field and use brackets for classes
modulo cubes. For a scalar class $[r]$, put $m=1-a$. The
criterion is solubility of
$$
 x^3+r^2y^3+mr z^3=3rxyz.                                     \tag{1}
$$
We use the following elementary rules.

* If $v(a)>0$, the primary group is zero. For a noncube r, write
  (1) as $N(x+\sqrt[3]{r^2}y+\sqrt[3]r z)=ar z^3$. For an
  unramified class r is a noncube unit, and the left side is a
  unit on primitive triples by residue independence. For a ramified
  class use inversion and scaling to arrange $v(r)=1$. The left
  side has valuation $\min(3v(x),2+3v(y),1+3v(z))$, too small.
* If $v(a)\le0$ is a multiple of three, all units are primary.
  At $v(a)=0,\ v(m)>0$ this is the full condition of §4.
  At good reduction it follows from the unramified condition. For
  $v(a)<0$ scale z in (1) so the coefficient of $z^3$ is
  a unit and the mixed coefficient has positive valuation. The
  reduction for unit r is a smooth diagonal cubic, which has
  a point over the finite residue field, and Hensel applies.
* If $v(a)<0$ is not divisible by three, the primary subgroup is
  precisely $\langle[m]\rangle$. It contains $[m]$ by taking
  $x=0$ in (1). No noncube unit r can occur, since the first
  two cubic terms have sum of valuation $\min(3v(x),3v(y))$
  by the residue test, the third has different valuation modulo
  three, and their minimum is strictly below $v(xyz)$.
  As $[m]$ has nonzero valuation modulo three, this suffices.

All references to the class of m in these rules concern the
subgroup of scalar classes, with the actual coefficient m in (1).

## 1. The rescaled triangle equation

Interchange $s$ and $1/s$ if needed. This negates both scalar
classes and leaves a fixed. When s is small, $2s-1$ is a cube.
Thus we need only treat s a unit, and then for $p=2$ the row
is again a cube. Assume $p>3$ and a nonzero row. If $s\equiv1/2$
use $1/s\equiv2$ instead. Then $r_0=2s-1$ is a noncube unit
and $s\not\equiv1$. Moreover $s\not\equiv-1$. Indeed
$H\equiv9/8$ would make 3 a cube in the residue field, hence
also $r_0\equiv-3$.

Divide $Y$ in §4 by $F/(s-1)$, where
$F=s^2+2s+4,\ G=4s^2+2s+1$, and denote the new variable by y.
Put $z=y^3$. Write
$$
\begin{gathered}
 A=\frac{(2s-1)F}{4s^2(2-s)(s-1)},\quad
 B=-\frac{(2s-1)(s-1)}{2s(2-s)G},\quad
 c=\frac{G}{2s(s-1)},\\
 t=\frac{(2s^2+3s+2)^2}{2s(s-1)^2}=\tau,\qquad
 (z_i)_{i=1}^4=
 \left(\frac{(s+1)(2s-1)}{2s(2-s)},
 \frac{2s-1}{4(s+1)(2-s)},\frac1{s^2(2-s)},\frac{2s-1}{8s^3}\right).
\end{gathered}
$$
The symbols $A,B,t$ here are local to this note. Substitution
in Lemma 4.2 of moving.tex (the four triangle blocks) gives
$$
 W=B\frac{A-z}{B-z},\quad w=[W],\qquad
 a=\frac{t\prod_i(z-z_i)}{(y(z-A)+c(z-B))^3},\qquad
 B\frac{A-z_i}{B-z_i}=z_{5-i}.                               \tag{2}
$$
Also $[z_3]=[z_4]=\rho$ and $A/B=1-t$.

## 2. The region $s\not\equiv2$

Here $H=h^3$ is a unit, as are all $z_i$.
After inversion if needed we can take G a unit, since
$G-4F=-3(2s+5)$ and $F(-5/2)=21/4$, with the sole
possible common root at $p=7,\ s\equiv1$, already excluded.
The inversion keeps $2s-1$ a unit. Hence B,c are units,
and A,t are integral.

Suppose first t is a unit. At $v(y)<0$ we have $v(a)=0$.
At integral y, unless some $z_i\equiv z$, the valuation of a
is nonpositive and a multiple of three. Only $z_1,z_2$ can
match z. At either such match the identity
$(B-z_i)(B-z_{5-i})=B(B-A)$ shows both factors are units.
Hence $W\equiv z_{5-i}$ is a noncube unit. The three elementary
rules now give the assertion.

If t has positive valuation then $H\equiv1$, hence D is a cube
unit. All four $z_i$ are noncube units since their classes are
$-\rho\pm\sigma,\rho,\rho$. Also $A\equiv B$ is one of them
modulo the maximal ideal by the same product identity. Thus W is
a noncube unit at every y, and again the rules suffice.

## 3. The region $s\equiv2$

Here $n=v(h)>0$. Replace $y,z,A,B,z_i$ by their scaled values
$hy,Hz,HA,HB,Hz_i$, respectively, use $ch$ for c, and denote
the scaled quantities by hats. This scales W by a cube and
preserves a. Directly,
$$
 t\equiv64,\quad
 \widehat A\equiv\widehat z_1\equiv 27/64,\quad
 \widehat z_2\equiv\widehat z_3\equiv3/64,\quad
 \widehat z_4=Hz_4,\quad \rho=[3].
$$
Here $F\equiv12,\ G\equiv21$, so $v(c)\ge0$,
$v(\widehat B)=-v(c)$, and $c\widehat B$ is a unit,
also at $p=7$. We have
$$
 \frac{\widehat B}{\widehat B-\widehat z_1}\equiv\frac1{64},
 \qquad v(\widehat A-\widehat z_1)=3n                          \tag{3}
$$
by (2) and $\widehat A/\widehat B=1-t$. Indeed
$1-\widehat z_1/\widehat B\equiv t$.

At $v(\widehat y)<0$ the valuation of a is zero, since the
first term of the denominator dominates and each numerator
factor has valuation $3v(\widehat y)$.
At $v(\widehat y)>0$ the last numerator factor has valuation
$3\min(v(\widehat y),n)$, since $z_4$ is a noncube unit.
The other factors are units and the denominator's inner
expression has valuation at least $\min(v(\widehat y),n)$.
Thus $v(a)$ is a nonpositive multiple of three.
For $\widehat y$ a unit only the first numerator factor
can have positive valuation. Put
$\lambda=v(\widehat z-\widehat z_1)$. We need only treat
$\lambda>0$. Then $\widehat B/(\widehat B-\widehat z)$
is a unit congruent to $1/64$, so the second term of the
denominator's inner expression has valuation exactly n.

For $\lambda>3n$, (3) gives $v(a)=\lambda-3n>0$ and
$[\widehat W]=[\widehat z_4]=\rho\ne0$. For $\lambda=3n$,
$v(a)=0$. For $0<\lambda<3n$ we have
$v(a)\le\lambda-3\min(\lambda,n)<0$. Only
$3\nmid\lambda$ needs consideration. The valuation of
$\widehat W$ is $\lambda$, congruent to $v(m)$ modulo
three. Yet
$$
 \frac{\widehat W}{m}
 \ \sim\
 \frac{1/64}{64\,(24/64)^2(27/64)}
 \ \sim\ 3
$$
modulo cubes. Indeed $m\sim-a$, the denominator of a is
a cube, $(\widehat z-\widehat A)/(\widehat z-\widehat z_1)$
reduces to one, and the other three numerator factors give the
displayed differences. Consequently $[\widehat W]$ is not
a multiple of $[m]$. The last elementary rule excludes w.
This completes the proof.
